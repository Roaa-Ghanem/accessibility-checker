# Setup Guide 

Complete installation and setup instructions for the Accessibility Auto-Checker.

## Prerequisites

### System Requirements
- **Python 3.8 or higher**
- **pip** (Python package manager)
- **5MB disk space** for the tool and dependencies

### Verify Your Environment
```bash
# Check Python version
python --version
# Should output: Python 3.8.x or higher

# Check pip version
pip --version
# Should output: pip 20.x or higher
Step-by-Step Installation
Step 1: Get the Project
Option A: Clone Repository (Recommended)

bash
git clone https://github.com/Roaa-Ghanem/accessibility-checker.git
cd accessibility-checker
Option B: Download ZIP

Download the project ZIP from GitHub

Extract to a folder called accessibility-checker

Open terminal/command prompt in that folder

Step 2: Create Virtual Environment
Why use a virtual environment?

Isolates project dependencies

Prevents system Python conflicts

Ensures reproducible builds

Windows:

bash
# Create virtual environment
python -m venv env

# Activate environment
env\Scripts\activate

# Verify activation (should see (env) in prompt)
(env) PS C:\path\to\accessibility-checker>
macOS/Linux:

bash
# Create virtual environment
python3 -m venv env

# Activate environment
source env/bin/activate

# Verify activation (should see (env) in prompt)
(env) user@computer accessibility-checker %
Step 3: Install Dependencies
bash
# Install the package in development mode
pip install -e .

# This installs:
# - beautifulsoup4 (HTML parsing)
# - requests (HTTP client)
# - colorama (colored output)
# - rich (enhanced console)
# - lxml (fast HTML parser)
# - python-dotenv (environment variables)
# - pyyaml (YAML config support)
# - tqdm (progress bars)
Step 4: Verify Installation
bash
# Test basic functionality
python -m src.cli --version
# Expected output: Accessibility Auto-Checker v0.1.0

# Run a quick test scan
python -m src.cli tests/test_basic.html
# Should show accessibility issues found
Configuration Setup
Create Configuration File (Optional)
Basic config.json:

json
{
  "rules": {
    "enabled": {
      "images": true,
      "headings": true,
      "forms": true,
      "language": true,
      "links": true,
      "buttons": true,
      "tables": true,
      "viewport": true,
      "contrast": true
    }
  },
  "scan": {
    "timeout": 30,
    "max_file_size": 10485760
  }
}
Save as my-config.json and use:

bash
python -m src.cli https://example.com --config my-config.json
Troubleshooting
Common Issues
"ModuleNotFoundError: No module named 'src'"

bash
# Make sure you're in the project root directory
pwd  # Should show: /path/to/accessibility-checker

# Verify virtual environment is activated
# Should see (env) at start of prompt

# Use module execution, not direct file execution
python -m src.cli --help  # ✅ Correct
python src/cli.py --help  # ❌ Incorrect
Virtual Environment Not Activating (Windows)

bash
# If you get execution policy errors:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try again:
env\Scripts\activate
Dependencies Not Installing

bash
# Update pip first
python -m pip install --upgrade pip

# Install dependencies manually if needed
pip install beautifulsoup4 requests colorama rich lxml python-dotenv pyyaml tqdm

# Or install from requirements
pip install -r requirements.txt
SSL Certificate Errors (Corporate Networks)

bash
# Create config file to disable SSL verification
echo '{"scan": {"verify_ssl": false}}' > no-ssl-config.json
python -m src.cli https://example.com --config no-ssl-config.json
Environment Management
Leaving the Virtual Environment:

bash
deactivate
Re-activating Later:

bash
# Navigate to project directory
cd accessibility-checker

# Activate environment
# Windows:
env\Scripts\activate

# macOS/Linux:
source env/bin/activate
Updating Dependencies:

bash
# Update all packages
pip install --upgrade -e .

# Update specific package
pip install --upgrade beautifulsoup4
Platform-Specific Notes
Windows
Use cmd.exe or PowerShell (not WSL for this setup)

Paths use backslashes: env\Scripts\activate

File permissions might require running as Administrator

macOS
May need to use python3 instead of python

Ensure Xcode Command Line Tools are installed

Homebrew Python installations work well

Linux
Use system Python or install from source

May need to install development packages:

bash
sudo apt-get install python3-dev python3-venv
Verification Checklist
Python 3.8+ installed and accessible

Virtual environment created and activated

Dependencies installed successfully

Basic functionality test passes

Can scan a test file: python -m src.cli tests/test_basic.html

Getting Help
If you encounter issues:

Check this guide for your specific error

Verify each step in the verification checklist

Check the GitHub Issues for similar problems

Create a new issue with:

Your operating system

Python version

Complete error message

Steps to reproduce




pip install -e .
python run_test.py
python -m src.cli tests/test_basic.html
python -m src.cli tests/test_basic.html --verbose


File scanning (python -m src.cli file.html)
Scan websites: python -m src.cli https://any-site.com
Scan local files: python -m src.cli ./project-folder
Generate JSON for APIs: --format json --output report.json
Customize rules: --config my-rules.json
Filter by severity: --level high
Get detailed info: --verbose
JSON output (--format json)
Config files (--config config.json)