# src/reporters/console_reporter.py
from colorama import Fore, Style, init
from typing import List, Dict, Any

# Initialize colorama for cross-platform colored output
init(autoreset=True)

class ConsoleReporter:
    def generate_report(self, results: List[Dict[str, Any]], target: str, verbose: bool = False) -> str:
        """Generate a console-friendly accessibility report"""
        
        # Filter out error messages from actual violations
        errors = [r for r in results if 'error' in r]
        violations = [r for r in results if 'error' not in r]
        
        report_lines = []
        
        # Header
        report_lines.append(f"\n{Fore.CYAN}🏁 Accessibility Scan Report{Style.RESET_ALL}")
        report_lines.append(f"{Fore.CYAN}══════════════════════════{Style.RESET_ALL}")
        report_lines.append(f"Target: {target}")
        report_lines.append(f"Total issues found: {len(violations)}")
        
        # Show errors prominently at the top
        if errors:
            report_lines.append(f"\n{Fore.RED}❌ SCAN ERRORS ({len(errors)}){Style.RESET_ALL}")
            report_lines.append(f"{Fore.RED}{'─' * 50}{Style.RESET_ALL}")
            for error in errors:
                report_lines.append(f"{Fore.RED}• {error['error']}{Style.RESET_ALL}")
            report_lines.append("")  # Empty line for separation
                
        # If we only have errors and no violations
        if errors and not violations:
            report_lines.append(f"\n{Fore.YELLOW}⚠️  Scan completed with errors. No accessibility issues could be analyzed.{Style.RESET_ALL}")
            return "\n".join(report_lines)
        
        # If no violations found and no errors
        if not violations and not errors:
            report_lines.append(f"\n{Fore.GREEN}✅ No accessibility issues found!{Style.RESET_ALL}")
            return "\n".join(report_lines)
        
        # if errors:
        #     report_lines.append(f"Errors: {len(errors)}")
        
        # # If no violations found
        # if not violations:
        #     report_lines.append(f"\n{Fore.GREEN}✅ No accessibility issues found!{Style.RESET_ALL}")
        #     return "\n".join(report_lines)
        
        # Group by severity
        by_severity = {'high': [], 'medium': [], 'low': []}
        for violation in violations:
            by_severity[violation.get('severity', 'low')].append(violation)
        
        # Summary section
        report_lines.append(f"\n{Fore.WHITE}📊 Summary:{Style.RESET_ALL}")
        report_lines.append(f"  {Fore.RED}🔴 High: {len(by_severity['high'])}{Style.RESET_ALL}")
        report_lines.append(f"  {Fore.YELLOW}🟡 Medium: {len(by_severity['medium'])}{Style.RESET_ALL}")
        report_lines.append(f"  {Fore.BLUE}🔵 Low: {len(by_severity['low'])}{Style.RESET_ALL}")
        
        # Detailed issues section
        report_lines.append(f"\n{Fore.WHITE}📋 Issues by Severity:{Style.RESET_ALL}")
        
        for severity, issues in by_severity.items():
            if not issues:
                continue
                
            color = {
                'high': Fore.RED,
                'medium': Fore.YELLOW, 
                'low': Fore.BLUE
            }[severity]
            
            emoji = {'high': '🔴', 'medium': '🟡', 'low': '🔵'}[severity]
            
            report_lines.append(f"\n{color}{emoji} {severity.upper()} SEVERITY ({len(issues)}){Style.RESET_ALL}")
            report_lines.append(f"{color}{'─' * 50}{Style.RESET_ALL}")
            
            for i, issue in enumerate(issues, 1):
                report_lines.append(f"\n{color}{i}. {issue['rule']}{Style.RESET_ALL}")
                report_lines.append(f"   {Fore.WHITE}Message:{Style.RESET_ALL} {issue['message']}")
                report_lines.append(f"   {Fore.WHITE}Fix:{Style.RESET_ALL} {issue['fix']}")
                
                if verbose and 'element' in issue:
                    element = issue['element']
                    report_lines.append(f"   {Fore.WHITE}Element:{Style.RESET_ALL}")
                    report_lines.append(f"     Tag: {element.get('tag', 'N/A')}")
                    if element.get('attributes'):
                        report_lines.append(f"     Attributes: {element['attributes']}")
                    if element.get('text_content'):
                        report_lines.append(f"     Text: '{element['text_content']}'")
                    if element.get('snippet'):
                        report_lines.append(f"     Code: {element['snippet']}")
                
                if 'file' in issue:
                    report_lines.append(f"   {Fore.WHITE}File:{Style.RESET_ALL} {issue['file']}")
        
        # Errors section (if any)
        if errors:
            report_lines.append(f"\n{Fore.RED}❌ Errors:{Style.RESET_ALL}")
            for error in errors:
                report_lines.append(f"  - {error['error']}")
        
        # Footer with recommendations
        report_lines.append(f"\n{Fore.GREEN}💡 Recommendations:{Style.RESET_ALL}")
        if by_severity['high']:
            report_lines.append(f"  • Fix {len(by_severity['high'])} high severity issues first")
        if by_severity['medium']:
            report_lines.append(f"  • Address {len(by_severity['medium'])} medium priority issues")
        if by_severity['low']:
            report_lines.append(f"  • Review {len(by_severity['low'])} low priority issues")
        
        return "\n".join(report_lines)

    # def generate_report(self, results: List[Dict[str, Any]], target: str, verbose: bool = False) -> str:
    #     """Generate a console-friendly accessibility report"""
        
    #     # Filter out error messages from actual violations
    #     errors = [r for r in results if 'error' in r]
    #     violations = [r for r in results if 'error' not in r]
        
    #     report_lines = []
        
    #     # Header
    #     report_lines.append(f"\n{Fore.CYAN}🏁 Accessibility Scan Report{Style.RESET_ALL}")
    #     report_lines.append(f"{Fore.CYAN}══════════════════════════{Style.RESET_ALL}")
    #     report_lines.append(f"Target: {target}")
        