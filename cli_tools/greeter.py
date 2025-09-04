import click


@click.command()
@click.argument('name')
@click.option('--lang',
              help='Language to greet in (pt) (en) (es)',
              default='en')
def greet(name, lang):
    """Displays a greeting to the user"""
    if lang == 'pt':
        greeting = 'Olá'
    elif lang == 'es':
        greeting = 'Hola'
    elif lang == 'en':
        greeting = 'Hello'
    else:
        raise click.BadOptionUsage('lang', 'Unsupported language')

    click.echo(f"{greeting} {name}")
