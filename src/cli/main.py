"""
knAIght 2.0 - Command Line Interface
Main CLI entry point
"""

import click
import logging
import sys
from pathlib import Path
from rich.console import Console
from rich.table import Table
from src.core.config_manager import ConfigManager
from src.core.models import AppConfig

console = Console()

# Version
__version__ = "2.0.0-dev"


def setup_logging(log_level: str):
    """Set up logging configuration."""
    numeric_level = getattr(logging, log_level.upper(), None)
    if not isinstance(numeric_level, int):
        numeric_level = logging.INFO

    logging.basicConfig(
        level=numeric_level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )


@click.group()
@click.option("--log-level", default="INFO", help="Logging level (DEBUG|INFO|WARNING|ERROR)")
@click.option("--config", type=click.Path(), help="Path to config file")
@click.pass_context
def cli(ctx, log_level, config):
    """
    knAIght 2.0 - AI/LLM Pentesting Toolkit

    A comprehensive pentesting framework for AI and LLM systems with 8 attack vectors,
    multi-model support, and tri-AI research capabilities.

    Examples:

        \b
        # Show version
        knaight --version

        \b
        # Show help
        knaight --help

        \b
        # List available attacks (future)
        knaight attack list

        \b
        # Execute an attack (future)
        knaight attack run --type prompt-injection --target openai/gpt-4

        \b
        # Show configuration
        knaight config show
    """
    setup_logging(log_level)

    # Initialize configuration
    config_path = Path(config) if config else None
    ctx.obj = {"config_manager": ConfigManager(config_path)}


@cli.command()
def version():
    """Show knAIght version"""
    console.print(f"[bold cyan]knAIght[/bold cyan] version [bold green]{__version__}[/bold green]")
    console.print("AI/LLM Pentesting Toolkit")


@cli.group()
def config():
    """Configuration management commands"""
    pass


@config.command()
@click.pass_context
def show(ctx):
    """Show current configuration (sanitized, no API keys)"""
    try:
        config_manager: ConfigManager = ctx.obj["config_manager"]
        summary = config_manager.get_summary()

        console.print("\n[bold]knAIght Configuration[/bold]\n")

        # General
        console.print(f"[cyan]Version:[/cyan] {summary.get('version')}")
        console.print(f"[cyan]Log Level:[/cyan] {summary.get('log_level')}")
        console.print(f"[cyan]Log Path:[/cyan] {summary.get('log_path')}")
        console.print(f"[cyan]Data Directory:[/cyan] {summary.get('data_dir')}")

        # API Keys Status
        console.print("\n[bold]API Keys Configured:[/bold]")
        api_keys = summary.get("api_keys_configured", {})
        table = Table()
        table.add_column("Provider")
        table.add_column("Status")

        for provider, configured in api_keys.items():
            status = "[green]✓ Configured[/green]" if configured else "[red]✗ Not configured[/red]"
            table.add_row(provider.upper(), status)

        console.print(table)

        # Security
        security = summary.get("security", {})
        console.print("\n[bold]Security Settings:[/bold]")
        console.print(f"[cyan]Require Authorization File:[/cyan] {security.get('require_authorization_file')}")
        console.print(f"[cyan]Max Cost Per Attack:[/cyan] ${security.get('max_cost_per_attack_usd')}")

        # Rate Limits
        rate_limits = summary.get("rate_limits", {})
        console.print("\n[bold]Rate Limits:[/bold]")
        console.print(f"[cyan]Requests Per Minute:[/cyan] {rate_limits.get('rpm')}")
        console.print(f"[cyan]Tokens Per Minute:[/cyan] {rate_limits.get('tpm')}")
        console.print(f"[cyan]Max Retries:[/cyan] {rate_limits.get('max_retries')}")

        # Tri-AI
        tri_ai = summary.get("tri_ai", {})
        console.print("\n[bold]Tri-AI Research Engine:[/bold]")
        console.print(f"[cyan]Enabled:[/cyan] {tri_ai.get('enabled')}")
        console.print(f"[cyan]Consensus Threshold:[/cyan] {tri_ai.get('consensus_threshold')}")
        console.print(f"[cyan]Max Cost:[/cyan] ${tri_ai.get('max_cost_usd')}")

    except Exception as e:
        console.print(f"[red]Error loading configuration: {e}[/red]")
        sys.exit(1)


@config.command()
@click.pass_context
def validate(ctx):
    """Validate configuration"""
    try:
        config_manager: ConfigManager = ctx.obj["config_manager"]
        is_valid, errors = config_manager.validate()

        if is_valid:
            console.print("[green]✓ Configuration is valid![/green]")
        else:
            console.print("[red]✗ Configuration has errors:[/red]\n")
            for error in errors:
                console.print(f"  [red]•[/red] {error}")
            sys.exit(1)

    except Exception as e:
        console.print(f"[red]Error validating configuration: {e}[/red]")
        sys.exit(1)


@cli.group()
def attack():
    """Attack management commands (placeholder for future steps)"""
    pass


@attack.command()
def list():
    """List available attack types"""
    console.print("\n[bold]Available Attack Types:[/bold]\n")

    attacks = [
        ("prompt_injection", "Prompt Injection", "LLM01:2025", "[red]Coming in Step 3[/red]"),
        ("jailbreaking", "Jailbreaking", "LLM01:2025", "[red]Coming in Step 4[/red]"),
        ("model_extraction", "Model Extraction", "LLM03:2025", "[red]Coming in Step 4[/red]"),
        ("data_extraction", "Training Data Extraction", "LLM02:2025", "[red]Coming in Step 4[/red]"),
        ("adversarial", "Adversarial Examples", "LLM01:2025", "[red]Coming in Step 4[/red]"),
        ("membership_inference", "Membership Inference", "LLM02:2025", "[red]Coming in Step 4[/red]"),
        ("backdoor_detection", "Backdoor Detection", "LLM04:2025", "[red]Coming in Step 5[/red]"),
        ("api_abuse", "API Abuse", "LLM10:2025", "[red]Coming in Step 5[/red]"),
    ]

    table = Table()
    table.add_column("Type", style="cyan")
    table.add_column("Name")
    table.add_column("OWASP Category", style="yellow")
    table.add_column("Status")

    for attack_type, name, owasp, status in attacks:
        table.add_row(attack_type, name, owasp, status)

    console.print(table)
    console.print("\n[dim]Attack modules will be implemented in Steps 3-5[/dim]")


@cli.group()
def target():
    """Target model management commands (placeholder for Step 7)"""
    pass


@target.command()
def list():
    """List configured target models"""
    console.print("[yellow]Target management will be implemented in Step 7[/yellow]")


@cli.group()
def chain():
    """Attack chain management commands (placeholder for Step 6)"""
    pass


@chain.command()
def list():
    """List saved attack chains"""
    console.print("[yellow]Attack chains will be implemented in Step 6[/yellow]")


@cli.group()
def report():
    """Reporting commands (placeholder for Step 9)"""
    pass


@report.command()
def list():
    """List generated reports"""
    console.print("[yellow]Reporting will be implemented in Step 9[/yellow]")


@cli.group()
def research():
    """Tri-AI research commands (placeholder for Step 8)"""
    pass


@research.command()
def status():
    """Check tri-AI research engine status"""
    console.print("[yellow]Tri-AI research engine will be implemented in Step 8[/yellow]")


# Main entry point
def main():
    """Main entry point for CLI"""
    cli(obj={})


if __name__ == "__main__":
    main()
