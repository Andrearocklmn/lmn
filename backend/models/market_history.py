"""
Market history model.
"""
from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional

from sqlalchemy import (
    Column, Integer, String, Float, DateTime, ForeignKey, Enum, Index, Text
)
from sqlalchemy.orm import relationship

from .base import BaseModel


class MarketEventType(PyEnum):
    """Market event type enum."""
    SALE = "sale"
    LISTING = "listing"
    PRICE_CHANGE = "price_change"
    AUCTION_START = "auction_start"
    AUCTION_END = "auction_end"
    OFFER = "offer"
    WITHDRAWAL = "withdrawal"


class MarketHistory(BaseModel):
    """
    Market history tracking for listings.
    """
    __tablename__ = "market_history"
    
    # Foreign key to listing
    listing_id = Column(Integer, ForeignKey("listings.id"), nullable=False)
    
    # Event details
    event_type = Column(Enum(MarketEventType), nullable=False)
    price = Column(Float, nullable=True)
    previous_price = Column(Float, nullable=True)
    
    # Market data
    volume = Column(Integer, default=1, nullable=False)
    total_value = Column(Float, nullable=True)
    
    # Source and context
    source = Column(String(100), nullable=True)  # e.g., "eBay", "Amazon", "local"
    reference_id = Column(String(255), nullable=True)  # External reference ID
    notes = Column(Text, nullable=True)
    
    # Event timing
    event_timestamp = Column(DateTime, nullable=False, default=datetime.utcnow)
    
    # Relationships
    listing = relationship("Listing", back_populates="market_history")
    
    def __repr__(self) -> str:
        return f"<MarketHistory(id={self.id}, listing_id={self.listing_id}, event_type='{self.event_type}', price={self.price})>"


# Indexes
Index('ix_market_history_listing_event', MarketHistory.listing_id, MarketHistory.event_type)
Index('ix_market_history_price_time', MarketHistory.price, MarketHistory.event_timestamp)