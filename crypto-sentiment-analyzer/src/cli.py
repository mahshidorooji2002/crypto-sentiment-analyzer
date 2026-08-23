import click
from rich.console import Console
from src.sentiment import score_text, analyze_batch

console = Console()


@click.group()
def cli():
    """Crypto Sentiment Analyzer"""
    pass


@cli.command()
@click.argument("text")
def score(text):
    """Score a single piece of text"""
    result = score_text(text)
    console.print(result)


@cli.command()
@click.argument("file", type=click.File("r"))
def batch(file):
    """Analyze multiple lines from a file"""
    texts = [line.strip() for line in file if line.strip()]
    result = analyze_batch(texts)
    console.print(f"Average sentiment: {result['average_compound']}")
    console.print(f"Samples: {result['count']}")


if __name__ == "__main__":
    cli()
