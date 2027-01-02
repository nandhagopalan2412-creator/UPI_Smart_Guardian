"""Add user role constraint

Revision ID: e55c926c49d8
Revises: 4849d7c1bd51
Create Date: 2026-12-31 19:38:27.171908

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'e55c926c49d8'
down_revision = '4849d7c1bd51'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table("users") as batch_op:
        batch_op.create_check_constraint(
            "check_user_role",
            "role IN ('customer', 'admin')"
        )


def downgrade():
    with op.batch_alter_table("users") as batch_op:
        batch_op.drop_constraint(
            "check_user_role",
            type_="check"
        )