"""add productionHouse table

Revision ID: 62d4efbb6cd3
Revises: 
Create Date: 2025-12-11 13:46:01.888310

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '62d4efbb6cd3'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table(
        'production_house',
        sa.Column('production_id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('details', sa.Text(), nullable=True),
        sa.Column('country', sa.String(length=100), nullable=True),
        sa.Column('founded_year', sa.Integer(), nullable=True),
    )

def downgrade():
    op.drop_table('production_houses')

