"""drop_details_column_from_production_house

Revision ID: 91e6351c856f
Revises: 62d4efbb6cd3
Create Date: 2025-12-11 15:18:22.313745

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '91e6351c856f'
down_revision: Union[str, Sequence[str], None] = '62d4efbb6cd3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Drop the column "detail" from "production_house"
    op.drop_column('production_houses', 'details')


def downgrade():
    # If you want to restore it in downgrade
    op.add_column('production_houses', sa.Column('details', sa.String(), nullable=True))
