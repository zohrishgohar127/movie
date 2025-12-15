"""drop_production_house_table

Revision ID: 9128075df978
Revises: 9fb0643ad91b
Create Date: 2025-12-11 15:29:52.589576

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9128075df978'
down_revision: Union[str, Sequence[str], None] = '9fb0643ad91b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Drops the table
    op.drop_table('production_house')


def downgrade():
    # Optional: recreate the table if you want to rollback
    op.create_table(
        'production_house',
         sa.Column('production_id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('details', sa.Text(), nullable=True),
        sa.Column('country', sa.String(length=100), nullable=True),
        sa.Column('founded_year', sa.Integer(), nullable=True),
    )
