"""Static Application Security Testing scanner."""

import os
import ast
from typing import List
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class SASTScanner(Scanner):
    """Static analysis scanner for code security issues."""
    
    def __init__(self):
        super().__init__("sast_scanner")
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target using static analysis."""
        findings = []
        
        if os.path.isfile(target):
            if target.endswith('.py'):
                findings.extend(self._scan_python_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    if file.endswith('.py'):
                        file_path = os.path.join(root, file)
                        findings.extend(self._scan_python_file(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_python_file(self, file_path: str) -> List[Finding]:
        """Scan a Python file using AST."""
        findings = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                tree = ast.parse(content, filename=file_path)
                
                # Check for dangerous functions
                for node in ast.walk(tree):
                    if isinstance(node, ast.Call):
                        if isinstance(node.func, ast.Name):
                            func_name = node.func.id
                            if func_name in ['eval', 'exec', 'compile']:
                                finding = Finding(
                                    finding_id=f"sast_{func_name}_{file_path}",
                                    title=f"Dangerous function {func_name} used",
                                    severity=Severity.HIGH,
                                    scanner_name=self.name,
                                    description=f"Use of {func_name} can lead to code injection"
                                )
                                finding.set_location(file_path, node.lineno)
                                findings.append(finding)
            
            self.stats["files_scanned"] += 1
        except SyntaxError:
            logger.warning(f"Syntax error in {file_path}, skipping")
        except Exception as e:
            logger.error(f"Error scanning Python file {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings

