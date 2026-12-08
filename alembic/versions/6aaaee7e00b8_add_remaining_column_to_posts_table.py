"""add remaining column to posts table

Revision ID: 6aaaee7e00b8
Revises: f2bbd69a67f1
Create Date: 2026-12-07 18:10:05.339790

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6aaaee7e00b8'
down_revision: Union[str, Sequence[str], None] = 'f2bbd69a67f1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column('published',sa.Boolean(),server_default='TRUE',nullable=False))
    op.add_column('posts',sa.Column('created_at',sa.TIMESTAMP(timezone=True),server_default=sa.text('now()'),nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts','published')
    op.drop_column('posts','created_at')
    pass
