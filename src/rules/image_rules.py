from typing import Dict, List, Any
from bs4 import BeautifulSoup
from .base_rule import Rule

class ImageAltTextRule(Rule):
    """Check for images missing alt text"""
    
    def check(self, soup: BeautifulSoup, source: str) -> List[Dict[str, Any]]:
        violations = []
        images = soup.find_all('img')
        
        for img in images:
            # Skip decorative images
            if (img.get('role') == 'presentation' or 
                img.get('aria-hidden') == 'true'):
                continue
                
            alt_text = img.get('alt')
            if alt_text is None:  # Missing alt attribute entirely
                violations.append({
                    'type': 'error',
                    'rule': 'image-missing-alt',
                    'element': self._extract_element_info(img),
                    'message': 'Image missing alt text',
                    'fix': 'Add descriptive alt text: <img alt="description of what the image shows">',
                    'severity': 'high',
                    'source': source
                })
            elif alt_text == '':  # Empty alt but not marked as decorative
                violations.append({
                    'type': 'warning', 
                    'rule': 'image-empty-alt',
                    'element': self._extract_element_info(img),
                    'message': 'Image has empty alt text but is not marked as decorative',
                    'fix': 'Add role="presentation" if decorative, or add descriptive alt text',
                    'severity': 'medium',
                    'source': source
                })
        
        return violations