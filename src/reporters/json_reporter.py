import json
from typing import List, Dict, Any
from datetime import datetime

class JSONReporter:
    def generate_report(self, results: List[Dict[str, Any]], target: str, verbose: bool = False) -> str:
        """Generate a JSON-formatted accessibility report"""
        
        # Filter out error messages from actual violations
        errors = [r for r in results if 'error' in r]
        violations = [r for r in results if 'error' not in r]
        
        # Group by severity for summary
        by_severity = {'high': [], 'medium': [], 'low': []}
        for violation in violations:
            by_severity[violation.get('severity', 'low')].append(violation)
        
        # Build the report structure
        report = {
            'metadata': {
                'tool': 'Accessibility Auto-Checker',
                'version': '0.1.0',
                'timestamp': datetime.now().isoformat(),
                'target': target,
                'scan_duration': 'N/A'  # Could be enhanced with timing
            },
            'summary': {
                'total_issues': len(violations),
                'by_severity': {
                    'high': len(by_severity['high']),
                    'medium': len(by_severity['medium']),
                    'low': len(by_severity['low'])
                },
                'errors': len(errors)
            },
            'issues': violations,
            'errors': errors
        }
        
        # Remove verbose element info if not requested
        if not verbose:
            for issue in report['issues']:
                if 'element' in issue:
                    # Keep only essential element info
                    element = issue['element']
                    if element and 'snippet' in element:
                        element['snippet'] = element['snippet'][:100] + '...' if len(element['snippet']) > 100 else element['snippet']
        
        return json.dumps(report, indent=2, ensure_ascii=False)