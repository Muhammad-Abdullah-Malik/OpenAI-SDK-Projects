"""
Database migration management script
"""
import sys
from pathlib import Path

import alembic.config
import click

@click.group()
def cli():
    """Database migration management script"""
    pass

@cli.command()
@click.argument('message')
def create(message):
    """Create a new migration revision"""
    alembicArgs = [
        '--raiseerr',
        'revision',
        '--autogenerate',
        '-m',
        message
    ]
    alembic.config.main(argv=alembicArgs)

@cli.command()
def upgrade():
    """Upgrade to the latest revision"""
    alembicArgs = [
        '--raiseerr',
        'upgrade',
        'head'
    ]
    alembic.config.main(argv=alembicArgs)

@cli.command()
@click.argument('revision', default='-1')
def downgrade(revision):
    """Downgrade to a previous revision"""
    alembicArgs = [
        '--raiseerr',
        'downgrade',
        revision
    ]
    alembic.config.main(argv=alembicArgs)

@cli.command()
def current():
    """Show current revision"""
    alembicArgs = [
        '--raiseerr',
        'current'
    ]
    alembic.config.main(argv=alembicArgs)

if __name__ == '__main__':
    # Add the project root to the Python path
    project_root = str(Path(__file__).parent.parent)
    if project_root not in sys.path:
        sys.path.append(project_root)
    
    cli()