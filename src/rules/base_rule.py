from abc import ABC, abstractmethod
from bs4 import BeautifulSoup
from typing import List, Dict, Any

class Rule(ABC):
    """Base class for all accessibility rules"""
    
    @abstractmethod
    def check(self, soup: BeautifulSoup, source: str) -> List[Dict[str, Any]]:
        pass
    
    def _extract_element_info(self, element) -> Dict[str, Any]:
        """Extract useful information about an element for reporting"""
        return {
            'tag': element.name,
            'attributes': dict(element.attrs),
            'snippet': str(element)[:200],  # First 200 characters
            'text_content': element.get_text().strip()[:100] if element.get_text() else None
        }