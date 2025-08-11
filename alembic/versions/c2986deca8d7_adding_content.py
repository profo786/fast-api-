"""adding content

Revision ID: c2986deca8d7
Revises: d821fb6ea5a6
Create Date: 2025-08-11 03:19:02.467058

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c2986deca8d7'
down_revision: Union[str, Sequence[str], None] = 'd821fb6ea5a6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts','content')
    pass
 