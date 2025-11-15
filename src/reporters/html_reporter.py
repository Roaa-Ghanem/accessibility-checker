from datetime import datetime
from typing import List, Dict, Any

class HTMLReporter:
    def generate_report(self, results: List[Dict[str, Any]], target: str, verbose: bool = False) -> str:
        """Generate a beautiful HTML accessibility report"""
        
        # Filter out error messages from actual violations
        errors = [r for r in results if 'error' in r]
        violations = [r for r in results if 'error' not in r]
        
        # Group by severity
        by_severity = {'high': [], 'medium': [], 'low': []}
        for violation in violations:
            by_severity[violation.get('severity', 'low')].append(violation)
        
        # Generate the HTML report
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Accessibility Scan Report - {target}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        .header {{
            background: white;
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            text-align: center;
        }}
        
        .header h1 {{
            color: #2c3e50;
            margin-bottom: 10px;
            font-size: 2.5em;
        }}
        
        .header .subtitle {{
            color: #7f8c8d;
            font-size: 1.2em;
        }}
        
        .summary-cards {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }}
        
        .card {{
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            text-align: center;
        }}
        
        .card.high {{
            border-top: 5px solid #e74c3c;
        }}
        
        .card.medium {{
            border-top: 5px solid #f39c12;
        }}
        
        .card.low {{
            border-top: 5px solid #3498db;
        }}
        
        .card.total {{
            border-top: 5px solid #2ecc71;
        }}
        
        .card h3 {{
            font-size: 1.1em;
            margin-bottom: 10px;
            color: #7f8c8d;
        }}
        
        .card .count {{
            font-size: 3em;
            font-weight: bold;
            margin: 10px 0;
        }}
        
        .card.high .count {{ color: #e74c3c; }}
        .card.medium .count {{ color: #f39c12; }}
        .card.low .count {{ color: #3498db; }}
        .card.total .count {{ color: #2ecc71; }}
        
        .issues-section {{
            background: white;
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }}
        
        .severity-section {{
            margin-bottom: 30px;
        }}
        
        .severity-header {{
            display: flex;
            align-items: center;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #ecf0f1;
        }}
        
        .severity-title {{
            font-size: 1.5em;
            font-weight: bold;
            margin-right: 15px;
        }}
        
        .severity-badge {{
            padding: 5px 15px;
            border-radius: 20px;
            color: white;
            font-weight: bold;
        }}
        
        .badge-high {{ background: #e74c3c; }}
        .badge-medium {{ background: #f39c12; }}
        .badge-low {{ background: #3498db; }}
        
        .issue-item {{
            background: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 15px;
            border-left: 5px solid #3498db;
        }}
        
        .issue-item.high {{ border-left-color: #e74c3c; }}
        .issue-item.medium {{ border-left-color: #f39c12; }}
        .issue-item.low {{ border-left-color: #3498db; }}
        
        .issue-header {{
            display: flex;
            justify-content: between;
            align-items: center;
            margin-bottom: 10px;
        }}
        
        .issue-rule {{
            font-weight: bold;
            color: #2c3e50;
            font-size: 1.1em;
        }}
        
        .issue-message {{
            color: #e74c3c;
            margin-bottom: 10px;
            font-weight: 500;
        }}
        
        .issue-fix {{
            background: #e8f4fd;
            padding: 15px;
            border-radius: 8px;
            margin: 10px 0;
        }}
        
        .issue-fix strong {{
            color: #2980b9;
        }}
        
        .metadata {{
            background: #34495e;
            color: white;
            border-radius: 15px;
            padding: 20px;
            margin-top: 20px;
            text-align: center;
        }}
        
        .no-issues {{
            text-align: center;
            padding: 50px;
            color: #27ae60;
            font-size: 1.5em;
        }}
        
        .errors-section {{
            background: #e74c3c;
            color: white;
            border-radius: 15px;
            padding: 25px;
            margin-bottom: 20px;
        }}
        
        @media (max-width: 768px) {{
            .summary-cards {{
                grid-template-columns: 1fr;
            }}
            
            .container {{
                padding: 10px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏁 Accessibility Scan Report</h1>
            <div class="subtitle">Generated with Accessibility Auto-Checker</div>
        </div>
"""
        
        # Errors section
        if errors:
            html += f"""
        <div class="errors-section">
            <h2>❌ Scan Errors ({len(errors)})</h2>
            <ul>
"""
            for error in errors:
                html += f'<li>{error["error"]}</li>'
            html += """
            </ul>
        </div>
"""
        
        # Summary cards
        html += f"""
        <div class="summary-cards">
            <div class="card total">
                <h3>Total Issues</h3>
                <div class="count">{len(violations)}</div>
                <div>Accessibility violations found</div>
            </div>
            <div class="card high">
                <h3>High Severity</h3>
                <div class="count">{len(by_severity['high'])}</div>
                <div>Critical issues</div>
            </div>
            <div class="card medium">
                <h3>Medium Severity</h3>
                <div class="count">{len(by_severity['medium'])}</div>
                <div>Important issues</div>
            </div>
            <div class="card low">
                <h3>Low Severity</h3>
                <div class="count">{len(by_severity['low'])}</div>
                <div>Minor issues</div>
            </div>
        </div>
"""
        
        # If no violations found
        if not violations and not errors:
            html += """
        <div class="issues-section">
            <div class="no-issues">
                ✅ No accessibility issues found!
            </div>
        </div>
"""
        else:
            # Issues by severity
            html += '<div class="issues-section">'
            
            for severity, issues in by_severity.items():
                if not issues:
                    continue
                    
                badge_class = f"badge-{severity}"
                severity_title = severity.upper()
                
                html += f"""
                <div class="severity-section">
                    <div class="severity-header">
                        <div class="severity-title">{severity_title} SEVERITY</div>
                        <div class="severity-badge {badge_class}">{len(issues)} issues</div>
                    </div>
"""
                
                for i, issue in enumerate(issues, 1):
                    issue_class = f"issue-item {severity}"
                    html += f"""
                    <div class="{issue_class}">
                        <div class="issue-header">
                            <div class="issue-rule">{i}. {issue['rule']}</div>
                        </div>
                        <div class="issue-message">{issue['message']}</div>
                        <div class="issue-fix">
                            <strong>Fix:</strong> {issue['fix']}
                        </div>
"""
                    if 'file' in issue:
                        html += f'<div><strong>File:</strong> {issue["file"]}</div>'
                    
                    if verbose and 'element' in issue and issue['element']:
                        element = issue['element']
                        html += '<div class="element-details"><strong>Element Details:</strong>'
                        if element.get('tag'):
                            html += f'<br>Tag: {element["tag"]}'
                        if element.get('attributes'):
                            html += f'<br>Attributes: {element["attributes"]}'
                        if element.get('text_content'):
                            html += f'<br>Text: {element["text_content"]}'
                        html += '</div>'
                    
                    html += '</div>'
                
                html += '</div>'
            
            html += '</div>'
        
        # Footer with metadata
        html += f"""
        <div class="metadata">
            <div><strong>Target:</strong> {target}</div>
            <div><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
            <div><strong>Tool:</strong> Accessibility Auto-Checker v0.1.0</div>
        </div>
    </div>
</body>
</html>
"""
        
        return html