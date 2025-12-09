"""Security rule definition and management."""

from typing import Dict, Any, List, Optional
from enum import Enum
from secaudit.models.severity import Severity


class RuleType(Enum):
    """Types of security rules."""
    VULNERABILITY = "vulnerability"
    SECRET = "secret"
    CONFIG = "config"
    DEPENDENCY = "dependency"
    COMPLIANCE = "compliance"
    CUSTOM = "custom"


class SecurityRule:
    """Represents a security rule for scanning."""
    
    def __init__(self, rule_id: str, name: str, rule_type: RuleType, 
                 pattern: str, severity: Severity, description: str = ""):
        self.rule_id = rule_id
        self.name = name
        self.rule_type = rule_type
        self.pattern = pattern
        self.severity = severity
        self.description = description
        self.enabled = True
        self.tags: List[str] = []
        self.metadata: Dict[str, Any] = {}
    
    def matches(self, content: str) -> bool:
        """Check if rule pattern matches content."""
        # TODO: Implement pattern matching logic
        return self.pattern in content
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert rule to dictionary."""
        return {
            "rule_id": self.rule_id,
            "name": self.name,
            "type": self.rule_type.value,
            "pattern": self.pattern,
            "severity": self.severity.value,
            "description": self.description,
            "enabled": self.enabled,
            "tags": self.tags,
            "metadata": self.metadata,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SecurityRule':
        """Create rule from dictionary."""
        rule = cls(
            rule_id=data["rule_id"],
            name=data["name"],
            rule_type=RuleType(data["type"]),
            pattern=data["pattern"],
            severity=Severity(data["severity"]),
            description=data.get("description", "")
        )
        rule.enabled = data.get("enabled", True)
        rule.tags = data.get("tags", [])
        rule.metadata = data.get("metadata", {})
        return rule


class RuleSet:
    """Collection of security rules."""
    
    def __init__(self, name: str):
        self.name = name
        self.rules: Dict[str, SecurityRule] = {}
    
    def add_rule(self, rule: SecurityRule):
        """Add a rule to the set."""
        self.rules[rule.rule_id] = rule
    
    def get_rule(self, rule_id: str) -> Optional[SecurityRule]:
        """Get a rule by ID."""
        return self.rules.get(rule_id)
    
    def get_enabled_rules(self) -> List[SecurityRule]:
        """Get all enabled rules."""
        return [r for r in self.rules.values() if r.enabled]
    
    def get_rules_by_type(self, rule_type: RuleType) -> List[SecurityRule]:
        """Get rules filtered by type."""
        return [r for r in self.rules.values() if r.rule_type == rule_type]

