"""add user_session column to signup table

Revision ID: f4319c2c1dbd
Revises: b5169990d5cb
Create Date: 2025-12-12 15:26:16.573636

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f4319c2c1dbd'
down_revision: Union[str, Sequence[str], None] = 'b5169990d5cb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Add user_session column with default False
    op.add_column(
        'signUp',
        sa.Column(
            'user_session',
            sa.Boolean(),
            nullable=False,
            server_default=sa.sql.expression.false()  # default False
        )
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('signUp', 'user_session')

