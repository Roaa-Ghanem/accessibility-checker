from bs4 import BeautifulSoup
from typing import List, Dict, Any
from .base_rule import Rule

class FormLabelRule(Rule):
    """Check that form inputs have associated labels"""
    
    def check(self, soup: BeautifulSoup, source: str) -> List[Dict[str, Any]]:
        violations = []
        inputs = soup.find_all(['input', 'textarea', 'select'])
        
        for input_elem in inputs:
            input_type = input_elem.get('type', 'text')
            
            # Skip hidden and button inputs
            if input_type in ['hidden', 'submit', 'button', 'reset']:
                continue
            
            input_id = input_elem.get('id')
            input_name = input_elem.get('name', 'unnamed')
            
            # Check if input has associated label
            if input_id:
                label = soup.find('label', {'for': input_id})
                if not label:
                    violations.append({
                        'type': 'error',
                        'rule': 'input-missing-label',
                        'element': self._extract_element_info(input_elem),
                        'message': f'Input field "{input_name}" missing associated label',
                        'fix': f'Add: <label for="{input_id}">Field description</label>',
                        'severity': 'high',
                        'source': source
                    })
            else:
                # Check for wrapping label
                parent_label = input_elem.find_parent('label')
                if not parent_label:
                    violations.append({
                        'type': 'error',
                        'rule': 'input-missing-label',
                        'element': self._extract_element_info(input_elem),
                        'message': f'Input field "{input_name}" missing label and ID',
                        'fix': 'Add ID and label, or wrap in label tag',
                        'severity': 'high',
                        'source': source
                    })
        
        return violations