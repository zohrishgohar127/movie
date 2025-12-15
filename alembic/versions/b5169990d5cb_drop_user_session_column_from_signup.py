"""drop user_session column from signup

Revision ID: b5169990d5cb
Revises: 7fc7f1f422f4
Create Date: 2025-12-12 15:25:05.558812

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b5169990d5cb'
down_revision: Union[str, Sequence[str], None] = '7fc7f1f422f4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Drop the column
    op.drop_column('signUp', 'user_session')


def downgrade():
    # Optional: add the column back if you downgrade
    op.add_column('signUp', sa.Column('user_session', sa.Boolean(), nullable=False, server_default=sa.sql.expression.false()))

