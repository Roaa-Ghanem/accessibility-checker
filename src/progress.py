from typing import Optional

try:
    from tqdm import tqdm
    TQDM_AVAILABLE = True
except ImportError:
    TQDM_AVAILABLE = False

class ProgressIndicator:
    def __init__(self, total: int, desc: str = "Processing"):
        self.total = total
        self.desc = desc
        self.current = 0
        
        if TQDM_AVAILABLE and total > 1:
            self.pbar = tqdm(total=total, desc=desc, unit="file")
            self.use_tqdm = True
        else:
            self.use_tqdm = False
            if total > 1:
                print(f"📊 {desc}: 0/{total}")
    
    def update(self, n: int = 1, status: str = ""):
        """Update progress"""
        self.current += n
        
        if self.use_tqdm:
            self.pbar.update(n)
            if status:
                self.pbar.set_postfix_str(status)
        else:
            if self.total > 1:
                print(f"📊 {self.desc}: {self.current}/{self.total} {status}")
    
    def close(self):
        """Close the progress indicator"""
        if self.use_tqdm:
            self.pbar.close()
        elif self.total > 1:
            print(f"✅ {self.desc}: Completed {self.current}/{self.total}")

def create_progress(total: int, desc: str = "Processing") -> ProgressIndicator:
    """Create a progress indicator"""
    return ProgressIndicator(total, desc)