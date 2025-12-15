"""
Price snapshot model.
"""
from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional

from sqlalchemy import (
    Column, Integer, String, Float, DateTime, ForeignKey, Enum, Index, Text, Boolean
)
from sqlalchemy.orm import relationship

from .base import BaseModel


class PriceSource(PyEnum):
    """Price source enum."""
    MANUAL = "manual"
    API = "api"
    SCRAPING = "scraping"
    MARKETPLACE = "marketplace"
    AUCTION = "auction"
    USER_REPORTED = "user_reported"


class PriceType(PyEnum):
    """Price type enum."""
    CURRENT = "current"
    ASK = "ask"
    BID = "bid"
    SOLD = "sold"
    LOWEST = "lowest"
    HIGHEST = "highest"
    AVERAGE = "average"
    MEDIAN = "median"


class PriceSnapshot(BaseModel):
    """
    Price snapshot model for tracking price history.
    """
    __tablename__ = "price_snapshots"
    
    # Foreign keys
    listing_id = Column(Integer, ForeignKey("listings.id"), nullable=False, index=True)
    
    # Price information
    price = Column(Float, nullable=False, index=True)
    currency = Column(String(3), default="USD", nullable=False)  # ISO 4217 currency code
    
    # Price details
    price_type = Column(Enum(PriceType), default=PriceType.CURRENT, index=True)
    quantity = Column(Integer, default=1, nullable=False)
    total_value = Column(Float, nullable=True)  # price * quantity
    
    # Source and verification
    source = Column(Enum(PriceSource), default=PriceSource.MANUAL, index=True)
    source_url = Column(String(500), nullable=True)
    source_reference = Column(String(255), nullable=True)  # External reference ID
    is_verified = Column(Boolean, default=False, index=True)
    
    # Market context
    marketplace = Column(String(100), nullable=True, index=True)
    seller_id = Column(Integer, nullable=True, index=True)  # References User table (not implemented yet)
    buyer_id = Column(Integer, nullable=True, index=True)  # References User table (not implemented yet)
    
    # Item condition and grade context
    condition = Column(String(50), nullable=True, index=True)
    grade = Column(String(20), nullable=True, index=True)
    
    # Location and shipping
    location = Column(String(255), nullable=True)
    shipping_cost = Column(Float, nullable=True)
    shipping_included = Column(Boolean, default=False, index=True)
    
    # Timing
    captured_at = Column(DateTime, nullable=False, default=datetime.utcnow, index=True)
    valid_until = Column(DateTime, nullable=True)
    
    # Quality and confidence metrics
    confidence_score = Column(Float, nullable=True)  # 0.0 to 1.0
    data_quality = Column(String(20), nullable=True, index=True)  # e.g., "high", "medium", "low"
    
    # Metadata
    notes = Column(Text, nullable=True)
    raw_data = Column(Text, nullable=True)  # JSON string of raw data
    
    # Relationships
    listing = relationship("Listing", back_populates="price_snapshots")
    
    def __repr__(self) -> str:
        return f"<PriceSnapshot(id={self.id}, listing_id={self.listing_id}, price={self.price}, source='{self.source}')>"


# Indexes
Index('ix_price_snapshot_listing_time', PriceSnapshot.listing_id, PriceSnapshot.captured_at)
Index('ix_price_snapshot_source_type', PriceSnapshot.source, PriceSnapshot.price_type)
Index('ix_price_snapshot_price_range', PriceSnapshot.price)
Index('ix_price_snapshot_marketplace', PriceSnapshot.marketplace, PriceSnapshot.captured_at)
Index('ix_price_snapshot_verified', PriceSnapshot.is_verified)
Index('ix_price_snapshot_confidence', PriceSnapshot.confidence_score)