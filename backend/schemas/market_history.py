"""
Market history schemas.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from enum import Enum

from .base import BaseSchema


class MarketEventType(str, Enum):
    """Market event type enum."""
    SALE = "sale"
    LISTING = "listing"
    PRICE_CHANGE = "price_change"
    AUCTION_START = "auction_start"
    AUCTION_END = "auction_end"
    OFFER = "offer"
    WITHDRAWAL = "withdrawal"


class MarketHistoryBase(BaseModel):
    """Base market history schema."""
    listing_id: int
    event_type: MarketEventType
    price: Optional[float] = Field(None, gt=0)
    previous_price: Optional[float] = Field(None, gt=0)
    volume: int = Field(default=1, gt=0)
    total_value: Optional[float] = Field(None, gt=0)
    source: Optional[str] = Field(None, max_length=100)
    reference_id: Optional[str] = Field(None, max_length=255)
    notes: Optional[str] = None
    event_timestamp: Optional[datetime] = None


class MarketHistoryCreate(MarketHistoryBase):
    """Schema for creating market history."""
    pass


class MarketHistoryUpdate(BaseModel):
    """Schema for updating market history."""
    event_type: Optional[MarketEventType] = None
    price: Optional[float] = Field(None, gt=0)
    previous_price: Optional[float] = Field(None, gt=0)
    volume: Optional[int] = Field(None, gt=0)
    total_value: Optional[float] = Field(None, gt=0)
    source: Optional[str] = Field(None, max_length=100)
    reference_id: Optional[str] = Field(None, max_length=255)
    notes: Optional[str] = None
    event_timestamp: Optional[datetime] = None


class MarketHistoryResponse(MarketHistoryBase, BaseSchema):
    """Schema for market history response."""
    pass


class MarketHistorySummary(BaseModel):
    """Schema for market history summary."""
    id: int
    listing_id: int
    event_type: MarketEventType
    price: Optional[float] = None
    source: Optional[str] = None
    event_timestamp: datetime

    class Config:
        from_attributes = True