import argparse
import sys
from pathlib import Path
from .scanner import AccessibilityScanner
from .reporters.console_reporter import ConsoleReporter
from .reporters.json_reporter import JSONReporter
from .config import Config
from .progress import create_progress
from .reporters.html_reporter import HTMLReporter

def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description='Accessibility Auto-Checker - Scan for web accessibility issues',
        epilog='Example: accessibility-checker https://example.com --format console --level high'
    )
    
    # Required argument: target (URL, file, or directory)
    parser.add_argument(
        'target',
        help='URL, file path, or directory to scan'
    )
    
    # Optional arguments
    parser.add_argument(
        '--format', '-f',
        choices=['console', 'json', 'html','simple'],
        default='console',
        help='Output format (default: console)'
    )
    
    parser.add_argument(
        '--output', '-o',
        help='Output file path (if not specified, prints to console)'
    )
    
    parser.add_argument(
        '--level', '-l',
        choices=['low', 'medium', 'high'],
        default='medium',
        help='Minimum severity level to report (default: medium)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Show detailed information about each issue'
    )
    
    parser.add_argument(
        '--config', '-c',
        help='Path to configuration file (JSON or YAML)'
    )
    
    parser.add_argument(
        '--version',
        action='store_true',
        help='Show version information'
    )
    
    args = parser.parse_args()
    
    # Show version and exit
    if args.version:
        print("Accessibility Auto-Checker v0.1.0")
        return
    
    # Initialize configuration
    config = Config(args.config)
    
    # Initialize scanner with config
    scanner = AccessibilityScanner(config)
    
    try:
        # Determine what type of target we have with better validation
        target = args.target
        
        # First, check if it's a URL
        if target.startswith(('http://', 'https://')):
            print(f"🌐 Scanning URL: {target}")
            results = scanner.scan_url(target)
        
        # Check if it's an existing file or directory
        elif Path(target).exists():
            file_path = Path(target)
            
            if file_path.is_file():
                # Check file extension for basic validation
                if file_path.suffix.lower() not in ['.html', '.htm']:
                    print(f"⚠️  Warning: {target} doesn't have .html/.htm extension")
                    # Ask for confirmation or proceed with warning
                    if not args.verbose:
                        print("   Use --verbose for more details")
                
                print(f"📄 Scanning file: {target}")
                results = scanner.scan_file(target)
            
            elif file_path.is_dir():
                print(f"📁 Scanning directory: {target}")
                results = scan_directory(scanner, target)
        
        else:
            # File doesn't exist - show clear error and exit
            error_result = [{"error": f"File or directory not found: {target}"}]
            reporter = ConsoleReporter()
            report = reporter.generate_report(error_result, target, args.verbose)
            print(report)
            sys.exit(1)
        
        # Filter results by severity
        filtered_results = filter_by_severity(results, args.level)

        # Generate and output report based on format
        if args.format == 'json':
            reporter = JSONReporter()
        elif args.format == 'html':
            reporter = HTMLReporter()
        else:
            reporter = ConsoleReporter()
            
        report = reporter.generate_report(filtered_results, target, args.verbose)
        
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"📊 Report saved to: {args.output}")
        else:
            print(report)  # This should print the report, not None
        
        # Exit with error code if high severity issues found
        high_issues = [r for r in filtered_results if r.get('severity') == 'high']
        if high_issues:
            sys.exit(1)
        else:
            sys.exit(0)
            
    except KeyboardInterrupt:
        print("\n❌ Scan cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

def scan_directory(scanner, directory_path: str):
    """Scan all HTML files in a directory with error handling"""
    try:
        path = Path(directory_path)
        
        if not path.exists():
            return [{"error": f"Directory not found: {directory_path}"}]
        
        if not path.is_dir():
            return [{"error": f"Path is not a directory: {directory_path}"}]
        
        html_files = list(path.glob('**/*.html'))
        html_files.extend(list(path.glob('**/*.htm')))  # Include .htm files
        
        if not html_files:
            return [{"error": f"No HTML files found in {directory_path}"}]
        
        print(f"📁 Found {len(html_files)} HTML files to scan...")
        # Create progress indicator
        progress = create_progress(len(html_files), "Scanning files")

        all_violations = []
        successful_scans = 0
        failed_scans = 0
        
        for html_file in html_files:
            try:
                progress.update(1, f"Scanning: {html_file.name}")

                file_violations = scanner.scan_file(str(html_file))

                # Check if scan returned errors
                if file_violations and len(file_violations) == 1 and 'error' in file_violations[0]:
                    failed_scans += 1
                else:
                    # Add file path to each violation for identification
                    for violation in file_violations:
                        violation['file'] = str(html_file)
                    all_violations.extend(file_violations)
                    successful_scans += 1
                    
            except Exception as e:
                failed_scans += 1
                all_violations.append({
                    "error": f"Scan failed for {html_file}: {str(e)}",
                    "file": str(html_file)
                })

        progress.close()
        print(f"✅ Successfully scanned {successful_scans} files, {failed_scans} failed")
        return all_violations
        
    except Exception as e:
        return [{"error": f"Directory scanning error for {directory_path}: {str(e)}"}]
    

def filter_by_severity(results: list, min_level: str) -> list:
    """Filter results by minimum severity level"""
    severity_levels = {'low': 1, 'medium': 2, 'high': 3}
    min_severity = severity_levels[min_level]
    
    filtered = []
    for result in results:
        if 'severity' in result:
            severity_value = severity_levels.get(result['severity'], 0)
            if severity_value >= min_severity:
                filtered.append(result)
        elif 'error' in result:  # Keep error messages
            filtered.append(result)
    
    return filtered

if __name__ == '__main__':
    main()