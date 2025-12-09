"""Metadata model for scan information."""

from typing import Dict, Any, Optional
from datetime import datetime


class ScanMetadata:
    """Metadata about a security scan."""
    
    def __init__(self):
        self.scan_id: Optional[str] = None
        self.scanner_version: str = "1.0.0"
        self.target_path: Optional[str] = None
        self.scan_type: Optional[str] = None
        self.start_time = datetime.now()
        self.end_time: Optional[datetime] = None
        self.scanners_used: list = []
        self.custom_data: Dict[str, Any] = {}
    
    def set_scan_id(self, scan_id: str):
        """Set scan identifier."""
        self.scan_id = scan_id
    
    def add_scanner(self, scanner_name: str):
        """Add scanner to list of used scanners."""
        if scanner_name not in self.scanners_used:
            self.scanners_used.append(scanner_name)
    
    def finalize(self):
        """Finalize metadata."""
        self.end_time = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert metadata to dictionary."""
        return {
            "scan_id": self.scan_id,
            "scanner_version": self.scanner_version,
            "target_path": self.target_path,
            "scan_type": self.scan_type,
            "start_time": self.start_time.isoformat(),
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "scanners_used": self.scanners_used,
            "custom_data": self.custom_data,
        }

