from typing import List, Dict, Any

from bs4 import BeautifulSoup
from .base_rule import Rule

class HeadingStructureRule(Rule):
    """Check for proper heading hierarchy"""
    
    def check(self, soup: BeautifulSoup, source: str) -> List[Dict[str, Any]]:
        violations = []
        headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
        
        if not headings:
            violations.append({
                'type': 'warning',
                'rule': 'no-headings',
                'element': None,
                'message': 'Page has no heading structure',
                'fix': 'Add heading tags (h1-h6) to structure your content',
                'severity': 'medium',
                'source': source
            })
            return violations
        
        # Check for multiple h1 tags
        h1_tags = [h for h in headings if h.name == 'h1']
        if len(h1_tags) > 1:
            violations.append({
                'type': 'warning',
                'rule': 'multiple-h1-tags',
                'element': self._extract_element_info(h1_tags[1]),  # Second h1
                'message': f'Found {len(h1_tags)} h1 tags, should have only one',
                'fix': 'Use only one h1 tag per page for main content',
                'severity': 'medium',
                'source': source
            })
        
        # Check heading hierarchy
        current_level = 0
        for heading in headings:
            level = int(heading.name[1])
            
            if level > current_level + 1 and current_level > 0:
                violations.append({
                    'type': 'warning',
                    'rule': 'heading-skip',
                    'element': self._extract_element_info(heading),
                    'message': f'Heading jump from h{current_level} to h{level}',
                    'fix': 'Maintain proper heading hierarchy without skipping levels',
                    'severity': 'medium',
                    'source': source
                })
            
            current_level = level
        
        return violations