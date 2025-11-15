from pathlib import Path
from bs4 import BeautifulSoup
from typing import List, Dict, Any
import requests
from .config import Config
import re
import warnings
from bs4 import MarkupResemblesLocatorWarning

# Suppress the filename warning
warnings.filterwarnings("ignore", category=MarkupResemblesLocatorWarning)

class AccessibilityScanner:
    def __init__(self, config: Config = None):
        self.violations = []
        self.config = config or Config()
    
    def scan_url(self, url: str) -> List[Dict[str, Any]]:
        """Scan a URL for accessibility issues with robust error handling"""
        try:
            print(f"🌐 Scanning URL: {url}")
            
            # Enhanced request with timeout and proper headers
            response = requests.get(
                url,
                timeout=30,  # 30 second timeout
                headers={
                    'User-Agent': self.config.get_scan_setting('user_agent'),
                    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                    # 'Accept-Language': 'en-US,en;q=0.5',
                },
                allow_redirects=True,
                verify=True  # SSL verification
            )
            
            # Check for successful response
            response.raise_for_status()
            
            # Check if content is HTML
            content_type = response.headers.get('content-type', '').lower()
            if 'text/html' not in content_type:
                return [{"error": f"URL returned non-HTML content: {content_type}"}]
            
            return self.scan_html(response.text, source=url)
            
        except requests.exceptions.Timeout:
            return [{"error": f"Request timeout (30s) for URL: {url}"}]
        except requests.exceptions.ConnectionError:
            return [{"error": f"Connection failed - check URL or network: {url}"}]
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                return [{"error": f"Page not found (404): {url}"}]
            elif e.response.status_code == 403:
                return [{"error": f"Access forbidden (403): {url}"}]
            else:
                return [{"error": f"HTTP error {e.response.status_code} for {url}"}]
        except requests.exceptions.TooManyRedirects:
            return [{"error": f"Too many redirects for URL: {url}"}]
        except requests.exceptions.RequestException as e:
            return [{"error": f"Network error for {url}: {str(e)}"}]
        except Exception as e:
            return [{"error": f"Unexpected error scanning {url}: {str(e)}"}]
        

    def scan_file(self, file_path: str) -> List[Dict[str, Any]]:
        """Scan a local HTML file with comprehensive error handling"""
        try:
            file_path = Path(file_path)
            
            if not file_path.exists():
                return [{"error": f"File not found: {file_path}"}]
            
            if not file_path.is_file():
                return [{"error": f"Path is not a file: {file_path}"}]
            
            # Check file extension as first validation
            if file_path.suffix.lower() not in ['.html', '.htm']:
                return [{"error": f"File is not HTML (extension: {file_path.suffix}): {file_path}"}]
            
            # Check file size (prevent scanning huge files)
            file_size = file_path.stat().st_size
            max_size = self.config.get_scan_setting('max_file_size') or 10 * 1024 * 1024  # 10MB default
            if file_size > max_size:
                return [{"error": f"File too large ({file_size} bytes). Maximum size is {max_size} bytes."}]
            
            if file_size == 0:
                return [{"error": f"File is empty: {file_path}"}]
            
            # print(f"📄 Scanning file: {file_path}")
            with open(file_path, 'r', encoding='utf-8') as file:
                html_content = file.read()
            
            # Basic HTML validation
            if not html_content.strip():
                return [{"error": f"File is empty or contains only whitespace: {file_path}"}]
            
            # More robust HTML detection
            html_content_lower = html_content.lower()
            is_html = ('<html' in html_content_lower or 
                    '<!doctype' in html_content_lower or
                    '<head' in html_content_lower or
                    '<body' in html_content_lower)
            
            if not is_html:
                return [{"error": f"File doesn't appear to be valid HTML: {file_path}"}]
                
            return self.scan_html(html_content, source=str(file_path))
            
        except PermissionError:
            return [{"error": f"Permission denied: {file_path}"}]
        except UnicodeDecodeError:
            return [{"error": f"File encoding error (not UTF-8): {file_path}"}]
        except Exception as e:
            return [{"error": f"Error reading file {file_path}: {str(e)}"}]

    def scan_html(self, html: str, source: str = "unknown") -> List[Dict[str, Any]]:
        """Scan HTML content for accessibility issues"""
        try:
            soup = BeautifulSoup(html, 'lxml')
            self.violations = []
            
            # Run all checks - ADD THE NEW ONES HERE
            self._check_images(soup, source)
            self._check_headings(soup, source)
            self._check_forms(soup, source)
            self._check_language(soup, source)      
            self._check_links(soup, source)        
            self._check_buttons(soup, source)       
            self._check_tables(soup, source)     
            self._check_viewport(soup, source)     
            self._check_color_contrast(soup, source)

            print(f"✅ Scanned with multiple accessibility rules")
            return self.violations
        except Exception as e:
            print(f"❌ Error during HTML scanning: {e}")
            return [{"error": f"HTML parsing error: {str(e)}"}]
        
    def _check_images(self, soup: BeautifulSoup, source: str):
        """Check for images missing alt text"""
        if not self.config.is_rule_enabled('images'):
            return
            
        images = soup.find_all('img')
        
        for img in images:
            # Skip decorative images
            if (img.get('role') == 'presentation' or 
                img.get('aria-hidden') == 'true'):
                continue
                
            alt_text = img.get('alt')
            if alt_text is None:  # Missing alt attribute entirely
                self.violations.append({
                    'type': 'error',
                    'rule': 'image-missing-alt',
                    'element': self._extract_element_info(img),
                    'message': 'Image missing alt text',
                    'fix': 'Add descriptive alt text: <img alt="description of what the image shows">',
                    'severity': self.config.get_rule_severity('image-missing-alt'),
                    'source': source
                })
            elif alt_text == '':  # Empty alt but not marked as decorative
                self.violations.append({
                    'type': 'warning', 
                    'rule': 'image-empty-alt',
                    'element': self._extract_element_info(img),
                    'message': 'Image has empty alt text but is not marked as decorative',
                    'fix': 'Add role="presentation" if decorative, or add descriptive alt text',
                    'severity': self.config.get_rule_severity('image-empty-alt'),
                    'source': source
                })
    
    def _check_headings(self, soup: BeautifulSoup, source: str):
        """Check for proper heading hierarchy"""
        headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
        
        if not headings:
            self.violations.append({
                'type': 'warning',
                'rule': 'no-headings',
                'element': None,
                'message': 'Page has no heading structure',
                'fix': 'Add heading tags (h1-h6) to structure your content',
                'severity': 'medium',
                'source': source
            })
            return
        
        # Check for multiple h1 tags
        h1_tags = [h for h in headings if h.name == 'h1']
        if len(h1_tags) > 1:
            self.violations.append({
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
                self.violations.append({
                    'type': 'warning',
                    'rule': 'heading-skip',
                    'element': self._extract_element_info(heading),
                    'message': f'Heading jump from h{current_level} to h{level}',
                    'fix': 'Maintain proper heading hierarchy without skipping levels',
                    'severity': 'medium',
                    'source': source
                })
            
            current_level = level
    
    def _check_forms(self, soup: BeautifulSoup, source: str):
        """Check that form inputs have associated labels"""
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
                    self.violations.append({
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
                    self.violations.append({
                        'type': 'error',
                        'rule': 'input-missing-label',
                        'element': self._extract_element_info(input_elem),
                        'message': f'Input field "{input_name}" missing label and ID',
                        'fix': 'Add ID and label, or wrap in label tag',
                        'severity': 'high',
                        'source': source
                    })
    
    def _extract_element_info(self, element) -> Dict[str, Any]:
        """Extract useful information about an element for reporting"""
        return {
            'tag': element.name,
            'attributes': dict(element.attrs),
            'snippet': str(element)[:200],  # First 200 characters
            'text_content': element.get_text().strip()[:100] if element.get_text() else None
        }

    def _check_language(self, soup: BeautifulSoup, source: str):
        """Check for missing language attribute"""
        html_tag = soup.find('html')
        if not html_tag:
            self.violations.append({
                'type': 'error',
                'rule': 'missing-html',
                'element': None,
                'message': 'HTML document missing html tag',
                'fix': 'Add proper HTML structure with <html> tag',
                'severity': 'high',
                'source': source
            })
            return
        
        if not html_tag.get('lang'):
            self.violations.append({
                'type': 'error',
                'rule': 'missing-lang',
                'element': self._extract_element_info(html_tag),
                'message': 'HTML missing language attribute',
                'fix': 'Add lang attribute to html tag: <html lang="en">',
                'severity': 'high',
                'source': source
            })
        else:
            # Check if language attribute is valid
            lang = html_tag.get('lang', '').strip()
            if not lang:
                self.violations.append({
                    'type': 'error',
                    'rule': 'empty-lang',
                    'element': self._extract_element_info(html_tag),
                    'message': 'HTML language attribute is empty',
                    'fix': 'Add valid language code: <html lang="en">',
                    'severity': 'high',
                    'source': source
                })
    
    def _check_links(self, soup: BeautifulSoup, source: str):
        """Check for links with non-descriptive text"""
        links = soup.find_all('a')
        
        for link in links:
            link_text = link.get_text().strip()
            href = link.get('href', '')
            
            # Check for empty link text
            if not link_text and not link.find(['img', 'aria-label']):
                self.violations.append({
                    'type': 'error',
                    'rule': 'link-empty-text',
                    'element': self._extract_element_info(link),
                    'message': 'Link has no text content',
                    'fix': 'Add descriptive text or aria-label to the link',
                    'severity': 'high',
                    'source': source
                })
            
            # Check for non-descriptive link text
            non_descriptive = ['click here', 'read more', 'learn more', 'here', 'link']
            if link_text.lower() in non_descriptive:
                self.violations.append({
                    'type': 'warning',
                    'rule': 'link-non-descriptive',
                    'element': self._extract_element_info(link),
                    'message': f'Link text "{link_text}" is not descriptive',
                    'fix': 'Use descriptive link text that explains the destination',
                    'severity': 'medium',
                    'source': source
                })
            
            # Check for links that open in new window without warning
            if link.get('target') == '_blank' and not link.get('rel'):
                self.violations.append({
                    'type': 'warning',
                    'rule': 'link-new-window',
                    'element': self._extract_element_info(link),
                    'message': 'Link opens in new window without security attributes',
                    'fix': 'Add rel="noopener noreferrer" to prevent security issues',
                    'severity': 'medium',
                    'source': source
                })

    def _check_buttons(self, soup: BeautifulSoup, source: str):
        """Check for buttons without proper labels"""
        buttons = soup.find_all('button')
        
        for button in buttons:
            button_text = button.get_text().strip()
            aria_label = button.get('aria-label')
            
            # Check for empty buttons
            if not button_text and not aria_label:
                self.violations.append({
                    'type': 'error',
                    'rule': 'button-empty',
                    'element': self._extract_element_info(button),
                    'message': 'Button has no text content or aria-label',
                    'fix': 'Add text content or aria-label to describe the button action',
                    'severity': 'high',
                    'source': source
                })
            
            # Check for generic button text
            generic_texts = ['submit', 'click', 'button', 'ok', 'cancel']
            if button_text.lower() in generic_texts and not aria_label:
                self.violations.append({
                    'type': 'warning',
                    'rule': 'button-generic',
                    'element': self._extract_element_info(button),
                    'message': f'Button text "{button_text}" is too generic',
                    'fix': 'Use specific text that describes the button action',
                    'severity': 'medium',
                    'source': source
                })

    def _check_tables(self, soup: BeautifulSoup, source: str):
        """Check for tables missing accessibility features"""
        tables = soup.find_all('table')
        
        for table in tables:
            # Check for tables without captions or headers
            caption = table.find('caption')
            headers = table.find(['th', 'thead'])
            
            if not caption and not table.get('aria-label') and not table.get('aria-labelledby'):
                self.violations.append({
                    'type': 'warning',
                    'rule': 'table-no-caption',
                    'element': self._extract_element_info(table),
                    'message': 'Table missing caption or accessible name',
                    'fix': 'Add <caption> or aria-label to describe the table purpose',
                    'severity': 'medium',
                    'source': source
                })
            
            if not headers:
                self.violations.append({
                    'type': 'warning',
                    'rule': 'table-no-headers',
                    'element': self._extract_element_info(table),
                    'message': 'Table missing header cells',
                    'fix': 'Use <th> elements for column/row headers',
                    'severity': 'medium',
                    'source': source
                })

    def _check_viewport(self, soup: BeautifulSoup, source: str):
        """Check for missing viewport meta tag"""
        viewport = soup.find('meta', attrs={'name': 'viewport'})
        
        if not viewport:
            self.violations.append({
                'type': 'warning',
                'rule': 'missing-viewport',
                'element': None,
                'message': 'Missing viewport meta tag',
                'fix': 'Add: <meta name="viewport" content="width=device-width, initial-scale=1.0">',
                'severity': 'medium',
                'source': source
            })
        else:
            viewport_content = viewport.get('content', '')
            if 'width=device-width' not in viewport_content:
                self.violations.append({
                    'type': 'warning',
                    'rule': 'viewport-invalid',
                    'element': self._extract_element_info(viewport),
                    'message': 'Viewport meta tag may not be optimized for mobile',
                    'fix': 'Use: <meta name="viewport" content="width=device-width, initial-scale=1.0">',
                    'severity': 'low',
                    'source': source
                })

    def _check_color_contrast(self, soup: BeautifulSoup, source: str):
        """Check for potential color contrast issues"""
        if not self.config.is_rule_enabled('contrast'):
            return
            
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
        
        self.violations.extend(violations)

    def _check_inline_styles(self, element, style: str, source: str):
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
                'severity': self.config.get_rule_severity('contrast-potential'),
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
                    'severity': self.config.get_rule_severity('contrast-light-text'),
                    'source': source
                })
        
        return violations

    def _check_small_text_contrast(self, element, source: str):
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
                        'severity': self.config.get_rule_severity('contrast-small-text'),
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