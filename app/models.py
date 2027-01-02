from datetime import datetime
from app.extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="customer")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    __table_args__ = (
        db.CheckConstraint(
            "role IN ('customer', 'admin')",
            name="check_user_role"
        ),
    )

class Wallet(db.Model):
    __tablename__ = "wallets"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    balance_paise = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    __table_args__ = (
        db.CheckConstraint(
            "balance_paise >= 0",
            name="check_wallet_balance_non_negative"
        ),
    )

class SavingsGoal(db.Model):
    __tablename__ = "savings_goals"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
    db.Integer,
    db.ForeignKey("users.id"),
    nullable=False,
    index=True
)
    name = db.Column(db.String(100), nullable=False)

    target_paise = db.Column(
        db.Integer,
        nullable=False
    )

    reserved_paise = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )
    __table_args__ = (
        db.CheckConstraint(
            "target_paise > 0",
            name="check_savings_goal_target_positive"
        ),
        db.CheckConstraint(
            "reserved_paise >= 0",
            name="check_savings_goal_reserved_non_negative"
        ),
    )
class SpendingLimit(db.Model):
    __tablename__ = "spending_limits"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    daily_cap_paise = db.Column(
        db.Integer,
        nullable=True
    )

    monthly_cap_paise = db.Column(
        db.Integer,
        nullable=True
    )

    __table_args__ = (
        db.CheckConstraint(
            "daily_cap_paise IS NULL OR daily_cap_paise >= 0",
            name="check_daily_cap_non_negative"
        ),
        db.CheckConstraint(
            "monthly_cap_paise IS NULL OR monthly_cap_paise >= 0",
            name="check_monthly_cap_non_negative"
        ),
    )
class Transaction(db.Model):
    __tablename__ = "transactions"

    id = db.Column(db.Integer, primary_key=True)

    request_id = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    reference = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    type = db.Column(db.String(20), nullable=False)

    status = db.Column(db.String(20), nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    category = db.Column(db.String(100), nullable=True)

    description = db.Column(db.String(255), nullable=True)

    related_txn_id = db.Column(
    db.Integer,
    db.ForeignKey("transactions.id"),
    nullable=True,
    index=True
)
    __table_args__ = (
        db.CheckConstraint(
            "type IN ('transfer', 'purchase', 'refund')",
            name="check_transaction_type"
        ),
        db.CheckConstraint(
            "status IN ('Pending', 'Completed', 'Failed')",
            name="check_transaction_status"
        ),
    )

class LedgerEntry(db.Model):
    __tablename__ = "ledger_entries"

    id = db.Column(db.Integer, primary_key=True)

    transaction_id = db.Column(
    db.Integer,
    db.ForeignKey("transactions.id"),
    nullable=False,
    index=True
)
    wallet_id = db.Column(
    db.Integer,
    db.ForeignKey("wallets.id"),
    nullable=False,
    index=True
)

    amount_paise = db.Column(
        db.Integer,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )
    __table_args__ = (
        db.CheckConstraint(
            "amount_paise != 0",
            name="check_ledger_amount_non_zero"
        ),
    )

class Merchant(db.Model):
    __tablename__ = "merchants"

    id = db.Column(db.Integer, primary_key=True)

    type = db.Column(db.String(20), nullable=False)

    name = db.Column(db.String(100), nullable=False)

    active = db.Column(db.Boolean, nullable=False, default=True)

    __table_args__ = (
        db.CheckConstraint(
            "type IN ('food', 'retail')",
            name="check_merchant_type"
        ),
    )


class Item(db.Model):
    __tablename__ = "items"

    id = db.Column(db.Integer, primary_key=True)

    merchant_id = db.Column(
    db.Integer,
    db.ForeignKey("merchants.id"),
    nullable=False,
    index=True
)
    name = db.Column(db.String(100), nullable=False)

    price_paise = db.Column(db.Integer, nullable=False)

    active = db.Column(db.Boolean, nullable=False, default=True)
    __table_args__ = (
        db.CheckConstraint(
            "price_paise >= 0",
            name="check_item_price_non_negative"
        ),
    )

class Variant(db.Model):
    __tablename__ = "variants"

    id = db.Column(db.Integer, primary_key=True)

    item_id = db.Column(
    db.Integer,
    db.ForeignKey("items.id"),
    nullable=False,
    index=True
)
    label = db.Column(db.String(100), nullable=False)

    price_paise = db.Column(db.Integer, nullable=False)

    stock = db.Column(db.Integer, nullable=False, default=0)

    __table_args__ = (
    db.CheckConstraint(
        "stock >= 0",
        name="check_variant_stock_non_negative"
    ),
    db.CheckConstraint(
        "price_paise >= 0",
        name="check_variant_price_non_negative"
    ),
    db.UniqueConstraint(
        "id",
        "item_id",
        name="unique_variant_item_pair"
    ),
)
class Cart(db.Model):
    __tablename__ = "carts"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    merchant_id = db.Column(
        db.Integer,
        db.ForeignKey("merchants.id"),
        nullable=False
    )
    active = db.Column(db.Boolean, nullable=False, default=True)
    __table_args__ = (
        db.Index(
            "uq_active_cart_user_merchant",
            "user_id",
            "merchant_id",
            unique=True,
            sqlite_where=db.text("active = 1")
        ),
    )
class CartItem(db.Model):
    __tablename__ = "cart_items"

    id = db.Column(db.Integer, primary_key=True)

    cart_id = db.Column(
        db.Integer,
        db.ForeignKey("carts.id"),
        nullable=False
    )

    variant_id = db.Column(
        db.Integer,
        db.ForeignKey("variants.id"),
        nullable=False,
        index=True
    )

    quantity = db.Column(db.Integer, nullable=False)

    __table_args__ = (
        db.CheckConstraint(
            "quantity > 0",
            name="check_cart_item_quantity_positive"
        ),
        db.UniqueConstraint(
            "cart_id",
            "variant_id",
            name="unique_cart_variant"
        ),
    )

class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)

    buyer_id = db.Column(
    db.Integer,
    db.ForeignKey("users.id"),
    nullable=False,
    index=True
)

    merchant_id = db.Column(
    db.Integer,
    db.ForeignKey("merchants.id"),
    nullable=False,
    index=True
)

    transaction_id = db.Column(
    db.Integer,
    db.ForeignKey("transactions.id"),
    nullable=False,
    index=True
)

    address = db.Column(db.String(255), nullable=False)

    status = db.Column(db.String(30), nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )
    __table_args__ = (
        db.CheckConstraint(
            "status IN ('Pending', 'Confirmed', 'Preparing', "
            "'Ready', 'OutForDelivery', 'Delivered', 'Cancelled')",
            name="check_order_status"
        ),
    )
class OrderItem(db.Model):
    __tablename__ = "order_items"

    id = db.Column(db.Integer, primary_key=True)

    order_id = db.Column(
    db.Integer,
    db.ForeignKey("orders.id"),
    nullable=False,
    index=True
)

    item_id = db.Column(
    db.Integer,
    db.ForeignKey("items.id"),
    nullable=False,
    index=True
)
    variant_id = db.Column(
    db.Integer,
    nullable=True
)

    quantity = db.Column(db.Integer, nullable=False)

    unit_price_paise = db.Column(
        db.Integer,
        nullable=False
    )

    __table_args__ = (
    db.CheckConstraint(
        "quantity > 0",
        name="check_order_item_quantity_positive"
    ),
    db.CheckConstraint(
        "unit_price_paise >= 0",
        name="check_order_item_price_non_negative"
    ),
    db.ForeignKeyConstraint(
        ["variant_id", "item_id"],
        ["variants.id", "variants.item_id"],
        name="fk_order_item_variant_item"
    ),
)

class OrderEvent(db.Model):
    __tablename__ = "order_events"

    id = db.Column(db.Integer, primary_key=True)

    order_id = db.Column(
        db.Integer,
        db.ForeignKey("orders.id"),
        nullable=False,
        index=True
    )

    status = db.Column(db.String(30), nullable=False)

    actor = db.Column(db.String(100), nullable=False)

    timestamp = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    __table_args__ = (
        db.CheckConstraint(
            "status IN ('Pending', 'Confirmed', 'Preparing', "
            "'Ready', 'OutForDelivery', 'Delivered', 'Cancelled')",
            name="check_order_event_status"
        ),
    )

class Notification(db.Model):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
    db.Integer,
    db.ForeignKey("users.id"),
    nullable=False,
    index=True
)

    message = db.Column(
        db.String(255),
        nullable=False
    )

    event_key = db.Column(
        db.String(100),
        nullable=False
    )

    read_at = db.Column(
        db.DateTime,
        nullable=True
    )

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "event_key",
            name="unique_user_event_notification"
        ),
    )

class AdminAudit(db.Model):
    __tablename__ = "admin_audit"

    id = db.Column(db.Integer, primary_key=True)

    admin_id = db.Column(
    db.Integer,
    db.ForeignKey("users.id"),
    nullable=False,
    index=True
)

    action = db.Column(
        db.String(100),
        nullable=False
    )

    target = db.Column(
        db.String(150),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

class ExpenseLabel(db.Model):
    __tablename__ = "expense_labels"

    id = db.Column(db.Integer, primary_key=True)

    transaction_id = db.Column(
        db.Integer,
        db.ForeignKey("transactions.id"),
        nullable=False,
        unique=True
    )

    predicted_category = db.Column(
        db.String(100),
        nullable=False
    )

    corrected_category = db.Column(
        db.String(100),
        nullable=True
    )