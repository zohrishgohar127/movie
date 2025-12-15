"""drop and recreate Date column

Revision ID: 1d8e6707d3b6
Revises: 4e6b178e61f9
Create Date: 2025-12-12 10:50:51.261340

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1d8e6707d3b6'
down_revision= 'f09201d71374'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.drop_column('signUp', 'Date')
    op.add_column('signUp', sa.Column('Date', sa.Date(), nullable=True))



def downgrade():
    op.drop_column('signUp', 'Date')
    op.add_column('signUp', sa.Column('Date', sa.Integer(), nullable=True))

