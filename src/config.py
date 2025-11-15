import json
import yaml
from pathlib import Path
from typing import Dict, Any, List

class Config:
    def __init__(self, config_path: str = None):
        self.default_config = {
            'rules': {
                'enabled': {
                    'images': True,
                    'headings': True,
                    'forms': True,
                    'language': True,
                    'links': True,
                    'buttons': True,
                    'tables': True,
                    'viewport': True,
                    'contrast': True
                },
                'severity': {
                    'image-missing-alt': 'high',
                    'image-empty-alt': 'medium',
                    'multiple-h1-tags': 'medium',
                    'heading-skip': 'medium',
                    'input-missing-label': 'high',
                    'missing-lang': 'high',
                    'link-empty-text': 'high',
                    'link-non-descriptive': 'medium',
                    'link-new-window': 'medium',
                    'button-empty': 'high',
                    'button-generic': 'medium',
                    'table-no-caption': 'medium',
                    'table-no-headers': 'medium',
                    'missing-viewport': 'medium',
                    'contrast-ratio': 'high',
                    'contrast-potential': 'medium',
                    'contrast-light-text': 'medium', 
                    'contrast-small-text': 'medium'
                }
            },
            'scan': {
                'max_pages': 100,
                'timeout': 30,
                'user_agent': 'Accessibility-Checker/0.1.0',
                'max_file_size': 10485760,  # 10MB in bytes
                'allow_redirects': True,
                'verify_ssl': True
            },
            'output': {
                'default_format': 'console',
                'include_timestamp': True,
                'show_passed_checks': False
            }
        }
        
        self.config = self.default_config.copy()
        
        if config_path and Path(config_path).exists():
            self.load_config(config_path)
    
    def load_config(self, config_path: str):
        """Load configuration from JSON or YAML file"""
        path = Path(config_path)
        
        try:
            if path.suffix.lower() in ['.json']:
                with open(path, 'r', encoding='utf-8') as f:
                    user_config = json.load(f)
            elif path.suffix.lower() in ['.yaml', '.yml']:
                with open(path, 'r', encoding='utf-8') as f:
                    user_config = yaml.safe_load(f)
            else:
                raise ValueError(f"Unsupported config format: {path.suffix}")
            
            # Deep merge user config with defaults
            self._deep_merge(self.config, user_config)
            
        except Exception as e:
            print(f"⚠️  Config loading error: {e}. Using defaults.")
    
    def _deep_merge(self, base: Dict, update: Dict):
        """Recursively merge two dictionaries"""
        for key, value in update.items():
            if isinstance(value, dict) and key in base and isinstance(base[key], dict):
                self._deep_merge(base[key], value)
            else:
                base[key] = value
    
    def is_rule_enabled(self, rule_category: str) -> bool:
        """Check if a rule category is enabled"""
        return self.config['rules']['enabled'].get(rule_category, True)
    
    def get_rule_severity(self, rule_name: str) -> str:
        """Get configured severity for a specific rule"""
        return self.config['rules']['severity'].get(rule_name, 'medium')
    
    def get_scan_setting(self, setting: str):
        """Get scan configuration setting"""
        return self.config['scan'].get(setting)
    
    def get_output_setting(self, setting: str):
        """Get output configuration setting"""
        return self.config['output'].get(setting)