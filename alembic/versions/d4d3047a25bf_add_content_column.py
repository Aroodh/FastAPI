"""add_content_column

Revision ID: d4d3047a25bf
Revises: 8d1571792884
Create Date: 2026-12-07 17:48:28.913872

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd4d3047a25bf'
down_revision: Union[str, Sequence[str], None] = '8d1571792884'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts','content')
    pass
