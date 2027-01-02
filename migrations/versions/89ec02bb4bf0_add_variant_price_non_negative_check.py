
"""Add variant price non-negative check

Revision ID: 89ec02bb4bf0
Revises: b2aa521c21e9
"""

from alembic import op


revision = '89ec02bb4bf0'
down_revision = 'b2aa521c21e9'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('variants') as batch_op:
        batch_op.create_check_constraint(
            'check_variant_price_non_negative',
            'price_paise >= 0'
        )


def downgrade():
    with op.batch_alter_table('variants') as batch_op:
        batch_op.drop_constraint(
            'check_variant_price_non_negative',
            type_='check'
        )
