"""
Listing model.
"""
from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional, List

from sqlalchemy import (
    Column, String, Text, Integer, Float, DateTime, Boolean, 
    ForeignKey, Enum, Index
)
from sqlalchemy.orm import relationship

from .base import BaseModel


class ListingStatus(PyEnum):
    """Listing status enum."""
    ACTIVE = "active"
    PENDING = "pending"
    SOLD = "sold"
    CANCELLED = "cancelled"
    DRAFT = "draft"


class Condition(PyEnum):
    """Item condition enum."""
    MINT = "mint"
    NEAR_MINT = "near_mint"
    EXCELLENT = "excellent"
    VERY_GOOD = "very_good"
    GOOD = "good"
    FAIR = "fair"
    POOR = "poor"


class Listing(BaseModel):
    """
    Listing model for items.
    """
    __tablename__ = "listings"
    
    # Basic information
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    
    # Classification
    category = Column(String(100), nullable=True, index=True)
    subcategory = Column(String(100), nullable=True, index=True)
    brand = Column(String(100), nullable=True, index=True)
    model = Column(String(100), nullable=True)
    
    # Item details
    condition = Column(Enum(Condition), nullable=False, index=True)
    sku = Column(String(100), unique=True, nullable=True, index=True)
    barcode = Column(String(100), nullable=True)
    
    # Pricing
    current_price = Column(Float, nullable=False, index=True)
    starting_price = Column(Float, nullable=True)
    buy_now_price = Column(Float, nullable=True)
    
    # Status and metadata
    status = Column(Enum(ListingStatus), default=ListingStatus.DRAFT, index=True)
    is_active = Column(Boolean, default=True, index=True)
    
    # Media
    primary_image_url = Column(String(500), nullable=True)
    
    # Relationships
    trades = relationship("Trade", back_populates="listing")
    market_history = relationship("MarketHistory", back_populates="listing")
    price_snapshots = relationship("PriceSnapshot", back_populates="listing")
    
    def __repr__(self) -> str:
        return f"<Listing(id={self.id}, title='{self.title}', status='{self.status}')>"


# Indexes
Index('ix_listing_status_active', Listing.status, Listing.is_active)
Index('ix_listing_category', Listing.category, Listing.subcategory)
Index('ix_listing_price_range', Listing.current_price)
Index('ix_listing_condition', Listing.condition)