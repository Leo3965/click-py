import click


@click.command()
@click.argument('xs', type=int, nargs=-1)
def subtract(xs):
    """Subtract numbers"""
    result = xs[0]
    for x in xs[1:]:
        result -= x

    click.echo(result)


@click.command()
@click.argument('xs', type=int, nargs=-1)
def add(xs):
    """Add numbers"""
    click.echo(sum(xs))
