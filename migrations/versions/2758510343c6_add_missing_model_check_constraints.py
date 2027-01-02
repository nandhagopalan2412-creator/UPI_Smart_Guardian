
"""Add missing model check constraints

Revision ID: 2758510343c6
Revises: 89ec02bb4bf0
"""

from alembic import op


revision = '2758510343c6'
down_revision = '89ec02bb4bf0'
branch_labels = None
depends_on = None


def upgrade():

    # Items
    with op.batch_alter_table('items') as batch_op:
        batch_op.create_check_constraint(
            'check_item_price_non_negative',
            'price_paise >= 0'
        )

    # Ledger entries
    with op.batch_alter_table('ledger_entries') as batch_op:
        batch_op.create_check_constraint(
            'check_ledger_amount_non_zero',
            'amount_paise != 0'
        )

    # Savings goals
    with op.batch_alter_table('savings_goals') as batch_op:
        batch_op.create_check_constraint(
            'check_savings_goal_target_positive',
            'target_paise > 0'
        )
        batch_op.create_check_constraint(
            'check_savings_goal_reserved_non_negative',
            'reserved_paise >= 0'
        )

    # Spending limits
    with op.batch_alter_table('spending_limits') as batch_op:
        batch_op.create_check_constraint(
            'check_daily_cap_non_negative',
            'daily_cap_paise IS NULL OR daily_cap_paise >= 0'
        )
        batch_op.create_check_constraint(
            'check_monthly_cap_non_negative',
            'monthly_cap_paise IS NULL OR monthly_cap_paise >= 0'
        )

    # Transactions: allow Pending status
    with op.batch_alter_table('transactions') as batch_op:
        batch_op.drop_constraint(
            'check_transaction_status',
            type_='check'
        )
        batch_op.create_check_constraint(
            'check_transaction_status',
            "status IN ('Pending', 'Completed', 'Failed')"
        )


def downgrade():

    # Restore old transaction status constraint
    with op.batch_alter_table('transactions') as batch_op:
        batch_op.drop_constraint(
            'check_transaction_status',
            type_='check'
        )
        batch_op.create_check_constraint(
            'check_transaction_status',
            "status IN ('Completed', 'Failed')"
        )

    # Spending limits
    with op.batch_alter_table('spending_limits') as batch_op:
        batch_op.drop_constraint(
            'check_monthly_cap_non_negative',
            type_='check'
        )
        batch_op.drop_constraint(
            'check_daily_cap_non_negative',
            type_='check'
        )

    # Savings goals
    with op.batch_alter_table('savings_goals') as batch_op:
        batch_op.drop_constraint(
            'check_savings_goal_reserved_non_negative',
            type_='check'
        )
        batch_op.drop_constraint(
            'check_savings_goal_target_positive',
            type_='check'
        )

    # Ledger entries
    with op.batch_alter_table('ledger_entries') as batch_op:
        batch_op.drop_constraint(
            'check_ledger_amount_non_zero',
            type_='check'
        )

    # Items
    with op.batch_alter_table('items') as batch_op:
        batch_op.drop_constraint(
            'check_item_price_non_negative',
            type_='check'
        )
