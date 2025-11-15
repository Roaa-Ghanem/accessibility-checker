# test_cli.py - Test the CLI functionality
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from cli import main

def test_cli_help():
    """Test that CLI help works"""
    print("Testing CLI help...")
    sys.argv = ['cli', '--help']
    try:
        main()
    except SystemExit:
        pass  # argparse calls sys.exit() after help

def test_cli_scan_file():
    """Test scanning a file"""
    print("\nTesting file scan...")
    sys.argv = ['cli', 'tests/test_basic.html', '--verbose']
    try:
        main()
    except SystemExit as e:
        print(f"Exit code: {e.code}")

if __name__ == '__main__':
    test_cli_help()
    test_cli_scan_file()