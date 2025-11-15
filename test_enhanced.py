# test_enhanced.py - Test the new accessibility rules
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from scanner import AccessibilityScanner

def main():
    print("🧪 Testing Enhanced Accessibility Scanner with New Rules...")
    
    scanner = AccessibilityScanner()
    
    # Test with our enhanced HTML file
    results = scanner.scan_file('tests/test_enhanced.html')
    
    print(f"\n📊 Enhanced Scan Results:")
    print(f"Found {len(results)} accessibility issues:")
    
    # Group by rule type to see new rules in action
    rule_counts = {}
    for result in results:
        rule = result['rule']
        rule_counts[rule] = rule_counts.get(rule, 0) + 1
    
    print(f"\n🔍 Rules Triggered:")
    for rule, count in sorted(rule_counts.items()):
        print(f"  {rule}: {count} issues")
    
    # Group by severity
    high_issues = [r for r in results if r.get('severity') == 'high']
    medium_issues = [r for r in results if r.get('severity') == 'medium']
    low_issues = [r for r in results if r.get('severity') == 'low']
    
    if high_issues:
        print(f"\n🔴 HIGH SEVERITY ({len(high_issues)}):")
        for i, issue in enumerate(high_issues[:5], 1):  # Show first 5
            print(f"   {i}. {issue['rule']}: {issue['message']}")
    
    if medium_issues:
        print(f"\n🟡 MEDIUM SEVERITY ({len(medium_issues)}):")
        for i, issue in enumerate(medium_issues[:5], 1):
            print(f"   {i}. {issue['rule']}: {issue['message']}")
    
    print(f"\n🎯 Summary: {len(high_issues)} high, {len(medium_issues)} medium, {len(low_issues)} low priority issues")
    print(f"📈 Total rules available: 11+ accessibility checks!")

if __name__ == "__main__":
    main()