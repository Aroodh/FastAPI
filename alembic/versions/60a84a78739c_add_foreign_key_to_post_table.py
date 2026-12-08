"""add foreign key to post table

Revision ID: 60a84a78739c
Revises: e782cc17aae8
Create Date: 2026-12-07 18:02:52.763829

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '60a84a78739c'
down_revision: Union[str, Sequence[str], None] = 'e782cc17aae8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
