"""Custom exceptions for security audit operations."""


class SecurityAuditException(Exception):
    """Base exception for security audit operations."""
    pass


class ScannerException(SecurityAuditException):
    """Exception raised by scanners."""
    pass


class ParserException(SecurityAuditException):
    """Exception raised by parsers."""
    pass


class ReporterException(SecurityAuditException):
    """Exception raised by reporters."""
    pass


class ConfigurationException(SecurityAuditException):
    """Exception raised for configuration errors."""
    pass


class ValidationException(SecurityAuditException):
    """Exception raised for validation errors."""
    pass

