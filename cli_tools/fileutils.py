import typing

import click


@click.command()
@click.argument('fo', type=click.File('a'))
def note(fo: typing.IO):
    """Write standard input to a given file"""
    click.echo('Enter lines of text below and CTRL+C to exit')

    try:
        while True:
            value = click.prompt('', prompt_suffix='>')
            fo.write(f'{value}\n')

    except click.Abort:
        click.echo(f'\noutput written to file {fo.name}')
    # note ~/notes.txt
    # note notes.txt


@click.command()
@click.argument('inputs', type=click.File('r'), nargs=-1)
@click.argument('output', type=click.File('w'))
def concat(inputs: typing.Collection[typing.IO], output: typing.IO):
    """Concatenates the contents of one or more files into a single file"""
    for f in inputs:
        for line in f:
            output.write(line)
        click.echo(f'Contents of {f.name} written to {output.name}')
        # concat file1.txt file2.txt file3.txt combined.txt
