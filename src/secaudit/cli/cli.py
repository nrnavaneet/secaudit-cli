"""Main CLI entry point."""

import click
from secaudit.core.engine import ScanEngine
from secaudit.core.config import ScanConfig
from secaudit.reporters.json_reporter import JsonReporter
from secaudit.reporters.html_reporter import HtmlReporter
from secaudit.reporters.markdown_reporter import MarkdownReporter
from secaudit.reporters.console_reporter import ConsoleReporter
from secaudit.scanners.vulnerability_scanner import VulnerabilityScanner
from secaudit.scanners.secret_scanner import SecretScanner
from secaudit.scanners.dependency_scanner import DependencyScanner
from secaudit.scanners.config_scanner import ConfigScanner
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


@click.group()
def cli():
    """Security Audit CLI - Comprehensive security scanning tool."""
    pass


@cli.command()
@click.argument('target', type=click.Path(exists=True))
@click.option('--scanners', help='Comma-separated list of scanners to use')
@click.option('--output', '-o', help='Output file path')
@click.option('--format', '-f', default='json', help='Output format (json, html, markdown, console)')
@click.option('--config', '-c', help='Configuration file path')
def scan(target, scanners, output, format, config):
    """Scan target for security vulnerabilities."""
    click.echo(f"Scanning {target}...")
    
    # Initialize engine
    engine = ScanEngine()
    
    # Register scanners
    engine.register_scanner(VulnerabilityScanner())
    engine.register_scanner(SecretScanner())
    engine.register_scanner(DependencyScanner())
    engine.register_scanner(ConfigScanner())
    
    # Load config
    scan_config = ScanConfig(config) if config else ScanConfig()
    
    # Run scan
    scanner_list = scanners.split(',') if scanners else None
    result = engine.scan(target, scanner_list, scan_config.config)
    
    # Generate report
    reporters = {
        'json': JsonReporter(),
        'html': HtmlReporter(),
        'markdown': MarkdownReporter(),
        'console': ConsoleReporter(),
    }
    
    reporter = reporters.get(format, JsonReporter())
    reporter.generate(result, output)
    
    click.echo(f"Scan complete. Found {len(result.findings)} issues.")


@cli.command()
def list_scanners():
    """List available scanners."""
    engine = ScanEngine()
    engine.register_scanner(VulnerabilityScanner())
    engine.register_scanner(SecretScanner())
    engine.register_scanner(DependencyScanner())
    engine.register_scanner(ConfigScanner())
    
    click.echo("Available scanners:")
    for scanner_name in engine.get_available_scanners():
        click.echo(f"  - {scanner_name}")


def main():
    """Main entry point."""
    cli()


if __name__ == '__main__':
    main()

