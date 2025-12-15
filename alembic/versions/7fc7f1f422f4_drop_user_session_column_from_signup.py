"""drop user_session column from signup

Revision ID: 7fc7f1f422f4
Revises: 65cbdfe4d14c
Create Date: 2025-12-12 15:22:34.371915

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7fc7f1f422f4'
down_revision: Union[str, Sequence[str], None] = '65cbdfe4d14c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Drop the column
    op.drop_column('signUp', 'user_session')


def downgrade():
    # Optional: add the column back if you downgrade
    op.add_column('signUp', sa.Column('user_session', sa.Boolean(), nullable=False, server_default=sa.sql.expression.false()))
