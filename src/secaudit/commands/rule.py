"""Rule management command."""

from secaudit.core.rule import SecurityRule, RuleType, RuleSet
from secaudit.models.severity import Severity


def create_rule(rule_id: str, name: str, pattern: str, severity: Severity) -> SecurityRule:
    """Create a new security rule."""
    return SecurityRule(rule_id, name, RuleType.CUSTOM, pattern, severity)


def load_ruleset(file_path: str) -> RuleSet:
    """Load rule set from file."""
    # TODO: Implement rule loading
    return RuleSet("default")

