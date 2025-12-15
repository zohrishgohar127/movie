"""drop signUp table

Revision ID: 675cce174a0d
Revises: 6ceec21c2d04
Create Date: 2025-12-12 15:01:13.074452

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '675cce174a0d'
down_revision: Union[str, Sequence[str], None] = '6ceec21c2d04'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.drop_table('signUp')  # drops the table

def downgrade():
    op.create_table(
        'signUp',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('user_name', sa.String, nullable=False),
        sa.Column('email', sa.String, nullable=False),
        sa.Column('password', sa.String, nullable=False),
        sa.Column('Date', sa.Date, nullable=True),
        # add other columns if needed
    )
