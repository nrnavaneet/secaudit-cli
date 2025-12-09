"""Main scanning engine that orchestrates all scanners."""

import os
from typing import List, Dict, Any, Optional
from secaudit.core.scanner import BaseScanner
from secaudit.core.registry import ScannerRegistry
from secaudit.core.context import ScanContext
from secaudit.models.scan_result import ScanResult
from secaudit.models.finding import Finding
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class ScanEngine:
    """Orchestrates multiple scanners to perform comprehensive security audits."""
    
    def __init__(self):
        self.registry = ScannerRegistry()
        self.context: Optional[ScanContext] = None
    
    def register_scanner(self, scanner: BaseScanner):
        """Register a scanner with the engine."""
        self.registry.register(scanner)
        logger.debug(f"Registered scanner: {scanner.name}")
    
    def scan(self, target_path: str, scanner_names: List[str] = None, 
             config: Dict[str, Any] = None) -> ScanResult:
        """
        Perform security scan on target path.
        
        Args:
            target_path: Directory or file to scan
            scanner_names: List of scanner names to use (None = all enabled)
            config: Configuration for scanners
            
        Returns:
            ScanResult containing all findings
        """
        if not os.path.exists(target_path):
            raise ValueError(f"Target path does not exist: {target_path}")
        
        self.context = ScanContext(target_path, config or {})
        result = ScanResult(target_path)
        
        scanners = self.registry.get_scanners(scanner_names)
        logger.info(f"Starting scan with {len(scanners)} scanners on {target_path}")
        
        for scanner in scanners:
            if not scanner.is_enabled():
                logger.debug(f"Skipping disabled scanner: {scanner.name}")
                continue
            
            try:
                logger.info(f"Running scanner: {scanner.name}")
                findings = scanner.scan(target_path, self.context.to_dict())
                result.add_findings(findings)
                logger.info(f"Scanner {scanner.name} found {len(findings)} issues")
            except Exception as e:
                logger.error(f"Error in scanner {scanner.name}: {e}", exc_info=True)
                result.add_error(scanner.name, str(e))
        
        result.finalize()
        return result
    
    def get_available_scanners(self) -> List[str]:
        """Get list of all available scanner names."""
        return self.registry.get_all_names()

