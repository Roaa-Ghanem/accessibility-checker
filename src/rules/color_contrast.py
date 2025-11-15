import re
from typing import List, Dict, Any
from bs4 import BeautifulSoup
from .base_rule import Rule

class ColorContrastRule(Rule):
    def check(self, soup: BeautifulSoup, source: str) -> List[Dict[str, Any]]:
        violations = []
        
        # Check inline styles for potential contrast issues
        elements_with_style = soup.find_all(style=True)
        
        for element in elements_with_style:
            style = element['style'].lower()
            violations.extend(self._check_inline_styles(element, style, source))
        
        # Check for very small text that needs higher contrast
        small_text_elements = soup.find_all(['small', 'span', 'div', 'p'])
        for element in small_text_elements:
            violations.extend(self._check_small_text_contrast(element, source))
        
        return violations
    
    def _check_inline_styles(self, element, style: str, source: str) -> List[Dict[str, Any]]:
        violations = []
        
        # Look for color declarations
        color_match = re.search(r'color\s*:\s*([^;]+)', style)
        background_match = re.search(r'background\s*:\s*([^;]+)', style) or re.search(r'background-color\s*:\s*([^;]+)', style)
        
        # Check for color without background (potential issue)
        if color_match and not background_match:
            violations.append({
                'type': 'warning',
                'rule': 'contrast-potential',
                'element': self._extract_element_info(element),
                'message': 'Element has text color but no background specified',
                'fix': 'Ensure sufficient color contrast ratio (4.5:1 for normal text)',
                'severity': 'medium',
                'source': source
            })
        
        # Check for light gray text (common contrast issue)
        if color_match:
            color_value = color_match.group(1).strip()
            if self._is_light_color(color_value):
                violations.append({
                    'type': 'warning',
                    'rule': 'contrast-light-text',
                    'element': self._extract_element_info(element),
                    'message': 'Light text color may have low contrast',
                    'fix': 'Use darker text color or ensure sufficient background contrast',
                    'severity': 'medium',
                    'source': source
                })
        
        return violations
    
    def _check_small_text_contrast(self, element, source: str) -> List[Dict[str, Any]]:
        violations = []
        
        # Check for very small text (likely needs higher contrast)
        text = element.get_text().strip()
        if len(text) > 0 and len(text) < 20:  # Very short text snippets
            style = element.get('style', '').lower()
            font_size_match = re.search(r'font-size\s*:\s*(\d+)px', style)
            
            if font_size_match:
                font_size = int(font_size_match.group(1))
                if font_size < 12:  # Very small text
                    violations.append({
                        'type': 'warning',
                        'rule': 'contrast-small-text',
                        'element': self._extract_element_info(element),
                        'message': f'Very small text ({font_size}px) may need higher contrast',
                        'fix': 'Increase font size or ensure high contrast ratio',
                        'severity': 'medium',
                        'source': source
                    })
        
        return violations
    
    def _is_light_color(self, color_value: str) -> bool:
        """Simple heuristic for light colors"""
        light_colors = [
            'white', '#fff', '#ffffff', '#fefefe', '#fafafa', 
            'lightgray', 'lightgrey', 'silver', 'gainsboro'
        ]
        
        # Check for named light colors
        if color_value.lower() in light_colors:
            return True
        
        # Check for hex light colors (simple brightness check)
        hex_match = re.search(r'#([0-9a-f]{6})', color_value.lower())
        if hex_match:
            hex_color = hex_match.group(1)
            # Simple brightness calculation
            r = int(hex_color[0:2], 16)
            g = int(hex_color[2:4], 16)
            b = int(hex_color[4:6], 16)
            brightness = (r * 299 + g * 587 + b * 114) / 1000
            return brightness > 180  # Threshold for "light" color
        
        return False