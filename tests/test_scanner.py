# Create a quick test script: test_scanner.py
from src.scanner import AccessibilityScanner

scanner = AccessibilityScanner()
results = scanner.scan_file('test_basic.html')

print(f"Found {len(results)} issues:")
for issue in results:
    print(f"- {issue['message']}")