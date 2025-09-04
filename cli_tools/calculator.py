import click


@click.command()
@click.argument('xs', type=int, nargs=-1)
@click.option('-v', '--verbose',
              help='Show additional output',
              is_flag=True,
              )
def subtract(xs, verbose):
    """Subtract numbers"""
    result = xs[0]
    for x in xs[1:]:
        result -= x

    if verbose:
        click.echo(f"Subtracting {' - '.join(map(str, xs))} = {result}")
    else:
        click.echo(result)


@click.command()
@click.argument('xs', type=int, nargs=-1)
@click.option('-v', '--verbose',
              help='Show additional output',
              is_flag=True,
              )
def add(xs, verbose):
    """Add numbers"""
    result = sum(xs)
    if verbose:
        click.echo(f"Adding {' + '.join(map(str, xs))} = {result}")
    else:
        click.echo(result)
