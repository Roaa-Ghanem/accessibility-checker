# Accessibility Auto-Checker 🔍

A powerful Python CLI tool that automatically scans web pages for accessibility issues and provides actionable fixes. Make your websites more inclusive by identifying common accessibility problems automatically.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-production--ready-brightgreen)

## ✨ Features

- **🎯 11+ Accessibility Rules** - Comprehensive WCAG 2.1 compliance checking
- **🌐 Multi-Input Support** - Scan URLs, local files, and directories
- **📊 Multiple Output Formats** - Console, JSON, and beautiful HTML reports
- **⚙️ Configurable Rules** - Customize rules and severity levels
- **🚀 Progress Indicators** - Real-time progress for batch operations
- **🛡️ Robust Error Handling** - Graceful degradation and clear error messages
- **🎨 Color Contrast Detection** - Advanced visual accessibility checking

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd accessibility-checker

# Create and activate virtual environment
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate

# Install the package
pip install -e .
Basic Usage
bash
# Scan a website
python -m src.cli https://example.com

# Scan a local file
python -m src.cli index.html

# Scan a directory
python -m src.cli ./website-folder

# Generate HTML report
python -m src.cli site.html --format html --output report.html

# Use custom configuration
python -m src.cli site.html --config my-config.json
📖 Documentation
For detailed documentation, see the docs/ directory:

📋 SETUP.md - Complete installation and setup guide

🚀 USAGE.md - Comprehensive usage examples and guides

🛠️ DEVELOPMENT.md - Developer guide and contribution guidelines

🎯 What It Checks
Current Accessibility Rules
Category	Rules	Severity
Images	Missing alt text, Empty alt without decorative role	High/Medium
Headings	Multiple H1 tags, Skipped heading levels	Medium
Forms	Inputs missing labels, Improper label associations	High
Language	Missing HTML lang attribute	High
Links	Empty link text, Non-descriptive text, New window security	High/Medium
Buttons	Empty buttons, Generic button text	High/Medium
Tables	Missing captions, Missing headers	Medium
Viewport	Missing viewport meta tag	Medium
Color Contrast	Potential contrast issues, Light text, Small text	Medium
📊 Output Examples
Console Output
text
🏁 Accessibility Scan Report
══════════════════════════
Target: https://example.com
Total issues found: 7

📊 Summary:
  🔴 High: 1
  🟡 Medium: 6
  🔵 Low: 0
JSON Output
json
{
  "metadata": { "tool": "Accessibility Auto-Checker", "version": "0.1.0" },
  "summary": { "total_issues": 7, "by_severity": { "high": 1, "medium": 6 } },
  "issues": [...]
}
HTML Reports
Beautiful, professional HTML reports with color-coded severity indicators and responsive design.

⚙️ Configuration
Create a config.json file to customize behavior:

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
    "timeout": 30,
    "max_file_size": 10485760
  }
}
🗂️ Project Structure
text
accessibility-checker/
├── src/                    # Source code
│   ├── scanner.py         # Main scanning logic (11+ rules)
│   ├── cli.py            # Command-line interface
│   ├── config.py         # Configuration system
│   ├── progress.py       # Progress indicators
│   └── reporters/        # Output formatters
│       ├── console_reporter.py
│       ├── json_reporter.py
│       └── html_reporter.py
├── tests/                # Test files and examples
├── docs/                # Documentation
│   ├── SETUP.md
│   ├── USAGE.md
│   └── DEVELOPMENT.md
├── config.example.json   # Example configuration
└── requirements.txt     # Dependencies
🔧 Advanced Usage
CI/CD Integration
bash
# Fail build on high-severity issues
python -m src.cli ./dist --level high --format json
Batch Processing
bash
# Scan multiple websites
python -m src.cli ./websites --output batch-report.html
Custom Rule Sets
bash
# Use specific accessibility level
python -m src.cli https://site.com --config wcag-aa.json
🤝 Contributing
We welcome contributions! Please see our Development Guide for:

Adding new accessibility rules

Code standards and practices

Testing guidelines

Pull request process

🐛 Troubleshooting
Common issues and solutions are covered in the Setup Guide.

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments
Built with BeautifulSoup4 for HTML parsing

Inspired by WCAG 2.1 accessibility guidelines

Uses community-driven accessibility best practices

Need help? Check our documentation or create an issue in the repository.

text

## 📚 **Documentation Structure Explanation**

### **Why Separate Documentation Files?**
docs/
├── SETUP.md # 🏗️ Foundation - Gets users running
├── USAGE.md # 🚀 Functionality - How to use the tool
└── DEVELOPMENT.md # 🛠️ Extension - How to contribute

text

### **1. SETUP.md - Installation Foundation**
**Purpose**: Get users from zero to running
```markdown
# Setup Guide

## Step-by-Step Installation
- Prerequisites verification
- Virtual environment setup
- Dependency installation
- Verification testing
- Troubleshooting common issues

## Target Audience: New Users