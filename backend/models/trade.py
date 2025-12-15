"""
Trade model.
"""
from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional

from sqlalchemy import (
    Column, Integer, String, Float, DateTime, ForeignKey, Enum, Index, Text, Boolean
)
from sqlalchemy.orm import relationship

from .base import BaseModel


class TradeStatus(PyEnum):
    """Trade status enum."""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"
    DISPUTED = "disputed"


class PaymentMethod(PyEnum):
    """Payment method enum."""
    CREDIT_CARD = "credit_card"
    DEBIT_CARD = "debit_card"
    PAYPAL = "paypal"
    BANK_TRANSFER = "bank_transfer"
    CRYPTO = "crypto"
    CASH = "cash"
    OTHER = "other"


class Trade(BaseModel):
    """
    Trade model for transactions.
    """
    __tablename__ = "trades"
    
    # Foreign keys
    listing_id = Column(Integer, ForeignKey("listings.id"), nullable=False, index=True)
    
    # Trade participants
    buyer_id = Column(Integer, nullable=False, index=True)  # References User table (not implemented yet)
    seller_id = Column(Integer, nullable=False, index=True)  # References User table (not implemented yet)
    
    # Trade details
    trade_price = Column(Float, nullable=False, index=True)
    quantity = Column(Integer, default=1, nullable=False)
    total_amount = Column(Float, nullable=False, index=True)
    
    # Status and timing
    status = Column(Enum(TradeStatus), default=TradeStatus.PENDING, index=True)
    trade_date = Column(DateTime, nullable=True, index=True)
    completion_date = Column(DateTime, nullable=True)
    
    # Payment information
    payment_method = Column(Enum(PaymentMethod), nullable=True)
    payment_status = Column(String(50), nullable=True, index=True)
    transaction_id = Column(String(255), nullable=True, index=True)
    
    # Shipping information
    shipping_cost = Column(Float, nullable=True)
    shipping_tracking = Column(String(255), nullable=True)
    estimated_delivery = Column(DateTime, nullable=True)
    actual_delivery = Column(DateTime, nullable=True)
    
    # External references
    marketplace = Column(String(100), nullable=True, index=True)  # e.g., "eBay", "Etsy", "local"
    external_trade_id = Column(String(255), nullable=True, index=True)
    marketplace_fee = Column(Float, nullable=True)
    
    # Metadata
    notes = Column(Text, nullable=True)
    is_verified = Column(Boolean, default=False, index=True)
    
    # Relationships
    listing = relationship("Listing", back_populates="trades")
    
    def __repr__(self) -> str:
        return f"<Trade(id={self.id}, listing_id={self.listing_id}, price={self.trade_price}, status='{self.status}')>"


# Indexes
Index('ix_trade_participants', Trade.buyer_id, Trade.seller_id)
Index('ix_trade_status_date', Trade.status, Trade.trade_date)
Index('ix_trade_marketplace', Trade.marketplace, Trade.external_trade_id)
Index('ix_trade_payment', Trade.payment_method, Trade.payment_status)