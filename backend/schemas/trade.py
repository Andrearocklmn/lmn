"""
Trade schemas.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from enum import Enum

from .base import BaseSchema


class TradeStatus(str, Enum):
    """Trade status enum."""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"
    DISPUTED = "disputed"


class PaymentMethod(str, Enum):
    """Payment method enum."""
    CREDIT_CARD = "credit_card"
    DEBIT_CARD = "debit_card"
    PAYPAL = "paypal"
    BANK_TRANSFER = "bank_transfer"
    CRYPTO = "crypto"
    CASH = "cash"
    OTHER = "other"


class TradeBase(BaseModel):
    """Base trade schema."""
    listing_id: int
    buyer_id: int
    seller_id: int
    trade_price: float = Field(..., gt=0)
    quantity: int = Field(default=1, gt=0)
    total_amount: float = Field(..., gt=0)
    status: TradeStatus = TradeStatus.PENDING
    trade_date: Optional[datetime] = None
    completion_date: Optional[datetime] = None
    payment_method: Optional[PaymentMethod] = None
    payment_status: Optional[str] = Field(None, max_length=50)
    transaction_id: Optional[str] = Field(None, max_length=255)
    shipping_cost: Optional[float] = Field(None, ge=0)
    shipping_tracking: Optional[str] = Field(None, max_length=255)
    estimated_delivery: Optional[datetime] = None
    actual_delivery: Optional[datetime] = None
    marketplace: Optional[str] = Field(None, max_length=100)
    external_trade_id: Optional[str] = Field(None, max_length=255)
    marketplace_fee: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None
    is_verified: bool = False


class TradeCreate(TradeBase):
    """Schema for creating a trade."""
    pass


class TradeUpdate(BaseModel):
    """Schema for updating a trade."""
    buyer_id: Optional[int] = None
    seller_id: Optional[int] = None
    trade_price: Optional[float] = Field(None, gt=0)
    quantity: Optional[int] = Field(None, gt=0)
    total_amount: Optional[float] = Field(None, gt=0)
    status: Optional[TradeStatus] = None
    trade_date: Optional[datetime] = None
    completion_date: Optional[datetime] = None
    payment_method: Optional[PaymentMethod] = None
    payment_status: Optional[str] = Field(None, max_length=50)
    transaction_id: Optional[str] = Field(None, max_length=255)
    shipping_cost: Optional[float] = Field(None, ge=0)
    shipping_tracking: Optional[str] = Field(None, max_length=255)
    estimated_delivery: Optional[datetime] = None
    actual_delivery: Optional[datetime] = None
    marketplace: Optional[str] = Field(None, max_length=100)
    external_trade_id: Optional[str] = Field(None, max_length=255)
    marketplace_fee: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None
    is_verified: Optional[bool] = None


class TradeResponse(TradeBase, BaseSchema):
    """Schema for trade response."""
    pass


class TradeSummary(BaseModel):
    """Schema for trade summary."""
    id: int
    listing_id: int
    trade_price: float
    quantity: int
    status: TradeStatus
    trade_date: Optional[datetime] = None
    marketplace: Optional[str] = None

    class Config:
        from_attributes = True