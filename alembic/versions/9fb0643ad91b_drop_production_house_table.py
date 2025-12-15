"""drop_production_house_table

Revision ID: 9fb0643ad91b
Revises: 91e6351c856f
Create Date: 2025-12-11 15:26:05.776055

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9fb0643ad91b'
down_revision: Union[str, Sequence[str], None] = '91e6351c856f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Drops the table
    op.drop_table('production_houses')


def downgrade():
    # Optional: recreate the table if you want to rollback
    op.create_table(
        'production_houses',
         sa.Column('production_id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('detail', sa.Text(), nullable=True),
        sa.Column('country', sa.String(length=100), nullable=True),
        sa.Column('founded_year', sa.Integer(), nullable=True),
    )
