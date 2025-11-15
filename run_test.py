# # run_test.py - Simple test runner
# import sys
# import os

# # Add src to path so we can import our modules
# sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

# from scanner import AccessibilityScanner

# def main():
#     print("🧪 Testing Accessibility Scanner...")
    
#     scanner = AccessibilityScanner()
    
#     # Test with our HTML file
#     results = scanner.scan_file('tests/test_basic.html')
    
#     print(f"\n📊 Scan Results:")
#     print(f"Found {len(results)} accessibility issues:")
    
#     for i, issue in enumerate(results, 1):
#         print(f"\n{i}. {issue['message']}")
#         print(f"   Severity: {issue['severity']}")
#         print(f"   Fix: {issue['fix']}")
#         print(f"   Element: {issue['element'][:80]}...")
    
#     print(f"\n🎯 Summary: {len(results)} issues need fixing")

# if __name__ == "__main__":
#     main()



# run_test.py - Enhanced test runner
import sys
import os

# Add src to path so we can import our modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from scanner import AccessibilityScanner

def main():
    print("🧪 Testing Enhanced Accessibility Scanner...")
    
    scanner = AccessibilityScanner()
    
    # Test with our HTML file
    results = scanner.scan_file('tests/test_basic.html')
    
    print(f"\n📊 Scan Results:")
    print(f"Found {len(results)} accessibility issues:")
    
    # Group by severity
    high_issues = [r for r in results if r.get('severity') == 'high']
    medium_issues = [r for r in results if r.get('severity') == 'medium']
    low_issues = [r for r in results if r.get('severity') == 'low']
    
    if high_issues:
        print(f"\n🔴 HIGH SEVERITY ({len(high_issues)}):")
        for i, issue in enumerate(high_issues, 1):
            print(f"   {i}. {issue['message']}")
    
    if medium_issues:
        print(f"\n🟡 MEDIUM SEVERITY ({len(medium_issues)}):")
        for i, issue in enumerate(medium_issues, 1):
            print(f"   {i}. {issue['message']}")
    
    if low_issues:
        print(f"\n🔵 LOW SEVERITY ({len(low_issues)}):")
        for i, issue in enumerate(low_issues, 1):
            print(f"   {i}. {issue['message']}")
    
    print(f"\n🎯 Summary: {len(high_issues)} high, {len(medium_issues)} medium, {len(low_issues)} low priority issues")

if __name__ == "__main__":
    main()