import typing
import requests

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


@click.command()
@click.argument('inputs', nargs=-1)
def download(inputs):
    """Downloads web resource from (url, filename) input pairs.

    Example:

      download http://xyz.com/p1.txt,page1.txt http://xyz.com/p2.txt,page2.txt

      This fetches web resources by url and saves them locally to filename.
    """

    with click.progressbar(inputs) as bar:
        for item in bar:
            url, file_name = item.split(',')
            response = requests.get(url)
            with open(file_name, 'w') as fo:
                fo.write(response.text)

    # download https://www.gutenberg.org/cache/epub/76811/pg76811.txt,crash-dive.txt
