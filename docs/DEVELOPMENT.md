## **3. DEVELOPMENT.md - Complete Development Guide**

**File: `docs/DEVELOPMENT.md`**
```markdown
# Development Guide

Comprehensive guide for developers contributing to the Accessibility Auto-Checker project.

## Project Architecture

### High-Level Overview
accessibility-checker/
├── src/ # Source Code
│ ├── scanner.py # Core scanning engine (11+ rules)
│ ├── cli.py # Command-line interface
│ ├── config.py # Configuration management
│ ├── progress.py # Progress indicators
│ └── reporters/ # Output formatters
│ ├── console_reporter.py
│ ├── json_reporter.py
│ └── html_reporter.py
├── tests/ # Test Suite
│ ├── test_basic.html
│ ├── test_enhanced.html
│ └── test_color_contrast.html
├── docs/ # Documentation
└── config files... # Configuration examples



### Core Components

#### 1. Scanner Engine (`src/scanner.py`)
- **Responsibility**: HTML parsing and rule execution
- **Key Classes**: `AccessibilityScanner`
- **Dependencies**: BeautifulSoup4, lxml

#### 2. CLI Interface (`src/cli.py`)  
- **Responsibility**: User interaction and command parsing
- **Key Functions**: `main()`, `scan_directory()`
- **Dependencies**: argparse, pathlib

#### 3. Configuration System (`src/config.py`)
- **Responsibility**: Settings management and validation
- **Key Classes**: `Config`
- **Features**: JSON/YAML support, hierarchical merging

#### 4. Reporter System (`src/reporters/`)
- **Responsibility**: Output formatting and presentation
- **Formats**: Console, JSON, HTML
- **Pattern**: Strategy pattern for output formats

## Development Setup

### Prerequisites
```bash
# Clone and setup
git clone https://github.com/Roaa-Ghanem/accessibility-checker.git
cd accessibility-checker

# Create virtual environment
python -m venv env
env\Scripts\activate on Windows # or source env/bin/activate  on Mac

# Install in development mode
pip install -e .

# Install development dependencies
pip install pytest black flake8 mypy
Development Workflow
bash
# 1. Make changes to code
# 2. Test locally
python -m src.cli tests/test_basic.html

# 3. Run code quality checks
black src/ tests/
flake8 src/ tests/
mypy src/

# 4. Run tests (when implemented)
pytest

# 5. Commit changes
git add .
git commit -m "feat: describe changes"
git push origin feature-branch
Adding New Accessibility Rules
Rule Implementation Pattern
Every accessibility rule follows this template:

python
def _check_rule_name(self, soup: BeautifulSoup, source: str):
    """Check for [specific accessibility issue]
    
    Args:
        soup: BeautifulSoup object of the HTML content
        source: Source identifier (URL or file path)
    
    WCAG Reference: [Link to WCAG guideline]
    """
    violations = []
    elements = soup.find_all('relevant_css_selector')
    
    for element in elements:
        if self._violates_condition(element):
            violations.append({
                'type': 'error',  # or 'warning'
                'rule': 'descriptive-rule-name',
                'element': self._extract_element_info(element),
                'message': 'Clear, user-friendly description',
                'fix': 'Specific, actionable instructions',
                'severity': 'high',  # or 'medium', 'low'
                'source': source
            })
    
    self.violations.extend(violations)
Step-by-Step Rule Creation
Step 1: Implement the Rule Method
python
def _check_custom_rule(self, soup: BeautifulSoup, source: str):
    """Check for videos missing captions"""
    violations = []
    videos = soup.find_all('video')
    
    for video in videos:
        if not video.get('caption') and not video.find('track'):
            violations.append({
                'type': 'error',
                'rule': 'video-missing-captions',
                'element': self._extract_element_info(video),
                'message': 'Video element missing captions or track element',
                'fix': 'Add <track kind="captions"> or provide caption file',
                'severity': 'high',
                'source': source
            })
    
    self.violations.extend(violations)
Step 2: Register the Rule
Add to scan_html method in scanner.py:

python
def scan_html(self, html: str, source: str = "unknown") -> List[Dict[str, Any]]:
    soup = BeautifulSoup(html, 'lxml')
    self.violations = []
    
    # Existing rules...
    self._check_images(soup, source)
    self._check_headings(soup, source)
    # ... other rules
    
    # Add new rule
    self._check_custom_rule(soup, source)  # ← NEW RULE
    
    return self.violations
Step 3: Update Configuration Defaults
Add to src/config.py in default config:

python
default_config = {
    'rules': {
        'enabled': {
            # ... existing rules
            'custom_rule': True  # ← ADD ENABLE FLAG
        },
        'severity': {
            # ... existing rules
            'video-missing-captions': 'high'  # ← ADD SEVERITY
        }
    }
}

Step 4: Create Test Cases
Add to tests/test_enhanced.html:

html
<!-- Test case for new rule -->
<video src="movie.mp4"></video>  <!-- Should trigger violation -->
<video src="movie.mp4">
    <track kind="captions" src="captions.vtt">
</video>  <!-- Should pass -->
Rule Categories
WCAG 2.1 Principle Groups
Perceivable (Guidelines 1.x)

Text alternatives (1.1)

Time-based media (1.2)

Adaptable (1.3)

Distinguishable (1.4)

Operable (Guidelines 2.x)

Keyboard accessible (2.1)

Enough time (2.2)

Seizures (2.3)

Navigable (2.4)

Understandable (Guidelines 3.x)

Readable (3.1)

Predictable (3.2)

Input assistance (3.3)

Robust (Guidelines 4.x)

Compatible (4.1)

Code Standards
Python Style Guide
PEP 8 compliance

Type hints for all function signatures

Google-style docstrings

80-character line length (when practical)

Example Code Standard
python
def scan_file(self, file_path: str) -> List[Dict[str, Any]]:
    """Scan a local HTML file for accessibility issues.
    
    Args:
        file_path: Path to the HTML file to scan
        
    Returns:
        List of accessibility violations found
        
    Raises:
        FileNotFoundError: If file doesn't exist
        PermissionError: If file cannot be read
    """
    # Implementation here...
Naming Conventions
Functions/Methods: snake_case

Classes: PascalCase

Variables: snake_case

Constants: UPPER_SNAKE_CASE

Private Methods: _leading_underscore

Testing Strategy
Test File Structure
text
tests/
├── test_basic.html          # Fundamental test cases
├── test_enhanced.html       # Comprehensive test cases
├── test_color_contrast.html # Specific feature tests
├── test_comprehensive.html  # Perfect accessibility example
└── test_errors.html         # Error condition tests
Running Tests
bash
# Run all tests
python -m pytest

# Run specific test file
python -m pytest tests/test_scanner.py

# Run with coverage
python -m pytest --cov=src

# Run with verbose output
python -m pytest -v
Test Development
python
# tests/test_scanner.py
import pytest
from src.scanner import AccessibilityScanner

class TestAccessibilityScanner:
    def test_image_alt_detection(self):
        """Test that missing alt text is detected."""
        scanner = AccessibilityScanner()
        html = '<img src="image.jpg">'  # Missing alt
        results = scanner.scan_html(html, "test")
        
        assert len(results) == 1
        assert results[0]['rule'] == 'image-missing-alt'
    
    def test_valid_html_passes(self):
        """Test that accessible HTML passes checks."""
        scanner = AccessibilityScanner()
        html = '''
        <!DOCTYPE html>
        <html lang="en">
        <head><meta name="viewport" content="width=device-width"></head>
        <body>
            <h1>Proper Page</h1>
            <img src="img.jpg" alt="Description">
        </body>
        </html>
        '''
        results = scanner.scan_html(html, "test")
        
        assert len(results) == 0
Configuration System
Adding Configuration Options
1. Define Default Value
python
# In src/config.py default_config
default_config = {
    'rules': {
        'enabled': {
            'new_feature': True  # ← NEW OPTION
        }
    },
    'scan': {
        'new_setting': 'default_value'  # ← NEW SETTING
    }
}
2. Add Getter Method
python
def get_new_setting(self) -> str:
    """Get the new configuration setting."""
    return self.config['scan'].get('new_setting', 'default_value')
3. Use in Code
python
# In scanner methods
if self.config.get_new_setting() == 'special_value':
    # Special behavior
Error Handling
Exception Hierarchy
text
Exception
├── ConfigError (custom)
├── ScanError (custom)
│   ├── NetworkError
│   ├── ParseError
│   └── ValidationError
└── ReportError (custom)
Adding New Error Types
python
class CustomError(Exception):
    """Base class for custom errors in the application."""
    
    def __init__(self, message: str, details: Dict[str, Any] = None):
        self.message = message
        self.details = details or {}
        super().__init__(self.message)

class NetworkError(CustomError):
    """Errors related to network operations."""
    pass
Performance Optimization
Profiling
bash
# Profile a scan
python -m cProfile -o profile.stats -m src.cli tests/test_enhanced.html

# Analyze profile
python -c "import pstats; p = pstats.Stats('profile.stats'); p.sort_stats('cumtime').print_stats(20)"
Optimization Tips
Use lxml parser for better performance

Cache compiled regex patterns

Limit DOM traversals in rule methods

Use generator expressions for large datasets

Documentation Standards
Code Documentation
Module docstrings: Overview of purpose and usage

Class docstrings: Responsibility and key methods

Function docstrings: Args, returns, raises, examples

Inline comments: Why, not what (code should be self-documenting)

Example Documentation
python
class HTMLReporter:
    """Generate beautiful HTML accessibility reports.
    
    This reporter creates professional, shareable HTML reports
    with color-coded severity indicators and responsive design.
    
    Features:
    - Gradient backgrounds and modern design
    - Summary cards with color-coded counts
    - Responsive layout for all devices
    - Print-friendly formatting
    """
    
    def generate_report(self, results: List[Dict], target: str, verbose: bool = False) -> str:
        """Generate HTML report from scan results.
        
        Args:
            results: List of accessibility violations
            target: Original scan target (URL or file path)
            verbose: Whether to include detailed element information
            
        Returns:
            HTML string of the generated report
            
        Example:
            >>> reporter = HTMLReporter()
            >>> html = reporter.generate_report([], 'test.html')
            >>> '<html>' in html
            True
        """
Release Process
Version Bumping
Major: Breaking changes to API or configuration

Minor: New features, rules, or reporters

Patch: Bug fixes and improvements

Release Checklist
Update version in src/__init__.py

Update CHANGELOG.md

Run full test suite

Update documentation

Create GitHub release

Update PyPI package (if published)

Contributing Guidelines
Pull Request Process
Fork the repository

Create feature branch: git checkout -b feature/amazing-feature

Commit changes: git commit -m 'feat: add amazing feature'

Push to branch: git push origin feature/amazing-feature

Open Pull Request

PR Requirements
✅ Tests added for new features

✅ Documentation updated

✅ Code follows style guidelines

✅ All tests pass

✅ No breaking changes (or documented if necessary)

Issue Labels
bug: Something isn't working

enhancement: New feature or improvement

documentation: Documentation improvements

good first issue: Good for newcomers

help wanted: Extra attention needed

Community Guidelines
Code of Conduct
Be respectful and inclusive

Welcome newcomers

Focus on constructive feedback

Assume good intentions

Getting Help
Documentation: Check these guides first

GitHub Issues: Search existing issues

Discussions: Use GitHub Discussions for questions

Community: Join our community chat

Ready to contribute? Pick an issue, discuss your approach, and submit a PR!


## **Documentation Structure Summary**

### **User Journey Through Documentation:**

1. **NEW USER** → `README.md` (Quick start, basic usage)
2. **SETUP** → `docs/SETUP.md` (Detailed installation, troubleshooting)  
3. **USAGE** → `docs/USAGE.md` (Advanced features, real-world examples)
4. **CONTRIBUTOR** → `docs/DEVELOPMENT.md` (Code standards, architecture)

### **Key Benefits:**

- **Progressive Disclosure**: Users get exactly what they need at each stage
- **Single Responsibility**: Each document has one clear purpose
- **Easy Maintenance**: Can update one document without affecting others
- **Professional Appearance**: Comprehensive documentation signals project maturity

This documentation structure will make your project incredibly accessible to users of all experience levels while maintaining high standards for contributors!