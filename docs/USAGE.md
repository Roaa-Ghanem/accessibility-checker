## **2. USAGE.md - Complete Usage Guide**

**File: `docs/USAGE.md`**
```markdown
# Usage Guide 

Comprehensive guide on using the Accessibility Auto-Checker for all your web accessibility testing needs.

## Quick Reference

### Basic Commands
```bash
# Scan a website
python -m src.cli https://example.com

# Scan a local file
python -m src.cli index.html

# Scan a directory
python -m src.cli ./website-folder

# Generate HTML report
python -m src.cli site.html --format html --output report.html
Input Types
Scanning Websites
bash
# Basic website scan
python -m src.cli https://example.com

# With specific protocol
python -m src.cli https://www.google.com
python -m src.cli http://localhost:3000

# Sites with authentication (if accessible)
python -m src.cli https://staging.example.com
Supported URL Features:

✅ HTTP and HTTPS protocols

✅ Redirect following

✅ Content type validation

✅ Timeout handling (30 seconds default)

✅ SSL certificate verification

Scanning Local Files
bash
# Single HTML file
python -m src.cli index.html

# Files with different extensions
python -m src.cli about.htm
python -m src.cli contact.html

# Files in subdirectories
python -m src.cli ./src/components/header.html
Supported File Types:

.html - Standard HTML files

.htm - Alternative HTML extension

Scanning Directories
bash
# Current directory
python -m src.cli .

# Specific directory
python -m src.cli ./src

# Parent directory
python -m src.cli ..

# Recursive scanning (automatic)
python -m src.cli ./project-root
Directory Scanning Features:

- Recursive file discovery

- Progress indicators for large directories

- Parallel processing for multiple files

- Individual file results with source tracking

Output Formats
Console Output (Default)
bash
python -m src.cli https://example.com
Features:

- Color-coded severity levels

- Summary statistics

- Grouped issue presentation

- Actionable fix recommendations

Example Output:

text
- Accessibility Scan Report
══════════════════════════
Target: https://example.com
Total issues found: 7

- Summary:
  🔴 High: 1
  🟡 Medium: 6
  🔵 Low: 0

- Issues by Severity:
🔴 HIGH SEVERITY (1)
──────────────────────────────────────────────────
1. image-missing-alt
   Message: Image missing alt text
   Fix: Add descriptive alt text...
JSON Output
bash
# JSON to console
python -m src.cli https://example.com --format json

# JSON to file
python -m src.cli https://example.com --format json --output report.json
Use Cases:

- CI/CD pipeline integration

- Data analysis and processing

- API responses

- Trend monitoring

JSON Structure:

json
{
  "metadata": {
    "tool": "Accessibility Auto-Checker",
    "version": "0.1.0",
    "timestamp": "2024-01-20T10:30:00Z",
    "target": "https://example.com"
  },
  "summary": {
    "total_issues": 7,
    "by_severity": {
      "high": 1,
      "medium": 6,
      "low": 0
    }
  },
  "issues": [
    {
      "type": "error",
      "rule": "image-missing-alt",
      "message": "Image missing alt text",
      "fix": "Add descriptive alt text...",
      "severity": "high",
      "source": "https://example.com"
    }
  ]
}
HTML Reports
bash
# Generate HTML report
python -m src.cli https://example.com --format html --output report.html

# Open the report
start report.html  # Windows
open report.html   # macOS
xdg-open report.html  # Linux
HTML Report Features:

- Beautiful, professional design

- Responsive layout for all devices

- Color-coded severity indicators

- Visual summary cards

- Print-friendly formatting

Advanced Options
Severity Filtering
bash
# Show only critical issues
python -m src.cli https://example.com --level high

# Show all issues including low priority
python -m src.cli https://example.com --level low

# Default: show medium and high issues
python -m src.cli https://example.com --level medium
Severity Levels:

🔴 High: Critical accessibility barriers

🟡 Medium: Important usability issues

🔵 Low: Minor issues and recommendations

Verbose Output
bash
# Detailed element information
python -m src.cli https://example.com --verbose

# Verbose with specific file
python -m src.cli index.html --verbose
Verbose Mode Includes:

- Element HTML snippets

- Tag names and attributes

- Text content previews

- Detailed element context

Configuration Files

bash
# Use custom configuration
python -m src.cli https://example.com --config my-config.json

# YAML configuration also supported
python -m src.cli https://example.com --config my-config.yaml
Configuration Example:

json
{
  "rules": {
    "enabled": {
      "images": true,
      "headings": false,
      "contrast": true
    },
    "severity": {
      "image-missing-alt": "high",
      "link-non-descriptive": "low"
    }
  },
  "scan": {
    "timeout": 60,
    "max_file_size": 5242880
  }
}
Real-World Examples
Development Workflow
bash
# Scan during development
python -m src.cli ./src --level high

# Generate report for team review
python -m src.cli ./dist --format html --output accessibility-review.html

# Check specific component
python -m src.cli ./src/components/button.html --verbose
CI/CD Integration
bash
# Fail build on accessibility issues
python -m src.cli ./dist --level high

# Generate JSON for CI system
python -m src.cli ./dist --format json --output accessibility-report.json

# Custom exit codes
python -m src.cli ./dist --level high
# Exit code 1 if high-severity issues found
# Exit code 0 if no high-severity issues
Quality Assurance
bash
# Batch scan multiple sites
python -m src.cli ./websites --format html --output qa-report.html

# Monitor specific accessibility rules
python -m src.cli https://prod.example.com --config images-only.json

# Track progress over time
python -m src.cli https://site.com --format json --output scan-$(date +%Y%m%d).json
Performance Tips
Large Directories
bash
# Use progress indicators (automatic)
python -m src.cli ./large-website

# Limit to specific subdirectories
python -m src.cli ./large-website/src/pages

# Use severity filtering to reduce output
python -m src.cli ./large-website --level high
Network Optimization
bash
# Increase timeout for slow sites
echo '{"scan": {"timeout": 60}}' > slow-site-config.json
python -m src.cli https://slow-site.com --config slow-site-config.json

# Disable SSL verification if needed
echo '{"scan": {"verify_ssl": false}}' > no-ssl-config.json
python -m src.cli https://internal-site.com --config no-ssl-config.json
Exit Codes
The tool uses standard exit codes for scripting:

0 - Success, no high-severity issues (or none found)

1 - High-severity accessibility issues found

2 - Command-line usage error

3 - Critical runtime error

Example in Script:

bash
#!/bin/bash
python -m src.cli ./dist --level high
if [ $? -eq 1 ]; then
    echo "Accessibility issues found - failing build"
    exit 1
else
    echo "No critical accessibility issues"
fi
Common Patterns
Pre-commit Hook
bash
#!/bin/bash
# .git/hooks/pre-commit
python -m src.cli ./src --level high
Scheduled Scanning
bash
#!/bin/bash
# cron job for daily scanning
cd /path/to/accessibility-checker
source env/bin/activate
python -m src.cli https://production-site.com --format html --output /reports/accessibility-$(date +%Y%m%d).html
Integration Test
bash
#!/bin/bash
# test-accessibility.sh
echo "Running accessibility tests..."
python -m src.cli ./build --level high --format json > accessibility-report.json

if [ $? -eq 1 ]; then
    echo "Accessibility test failed"
    cat accessibility-report.json | jq '.summary'
    exit 1
fi

echo "Accessibility test passed"