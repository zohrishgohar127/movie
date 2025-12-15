"""make production_id non-nullable in movies

Revision ID: 6cb2fe73e741
Revises: f4319c2c1dbd
Create Date: 2025-12-14 23:23:58.112491

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6cb2fe73e741'
down_revision: Union[str, Sequence[str], None] = 'f4319c2c1dbd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Set a default value for existing NULLs (if any)
    op.execute("UPDATE movies SET production_id = 1 WHERE production_id IS NULL")

    # Alter column to non-nullable
    op.alter_column('movies', 'production_id',
               existing_type=sa.Integer(),
               nullable=False)

def downgrade():
    op.alter_column('movies', 'production_id',
               existing_type=sa.Integer(),
               nullable=True)
