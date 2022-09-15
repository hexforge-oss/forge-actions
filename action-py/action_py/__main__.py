import click


@click.command()
@click.argument("name", default="world")
def main(name):
    """quick demo"""
    click.echo(f"hello, {name}")


if __name__ == "__main__":
    main()

# TODO: hook up core.normalize

# added --verbose flag
# wip: graceful-shutdown
