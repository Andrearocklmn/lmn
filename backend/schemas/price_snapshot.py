"""
Price snapshot schemas.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from enum import Enum

from .base import BaseSchema


class PriceSource(str, Enum):
    """Price source enum."""
    MANUAL = "manual"
    API = "api"
    SCRAPING = "scraping"
    MARKETPLACE = "marketplace"
    AUCTION = "auction"
    USER_REPORTED = "user_reported"


class PriceType(str, Enum):
    """Price type enum."""
    CURRENT = "current"
    ASK = "ask"
    BID = "bid"
    SOLD = "sold"
    LOWEST = "lowest"
    HIGHEST = "highest"
    AVERAGE = "average"
    MEDIAN = "median"


class PriceSnapshotBase(BaseModel):
    """Base price snapshot schema."""
    listing_id: int
    price: float = Field(..., gt=0)
    currency: str = Field(default="USD", max_length=3)
    price_type: PriceType = PriceType.CURRENT
    quantity: int = Field(default=1, gt=0)
    total_value: Optional[float] = Field(None, gt=0)
    source: PriceSource = PriceSource.MANUAL
    source_url: Optional[str] = Field(None, max_length=500)
    source_reference: Optional[str] = Field(None, max_length=255)
    is_verified: bool = False
    marketplace: Optional[str] = Field(None, max_length=100)
    seller_id: Optional[int] = None
    buyer_id: Optional[int] = None
    condition: Optional[str] = Field(None, max_length=50)
    grade: Optional[str] = Field(None, max_length=20)
    location: Optional[str] = Field(None, max_length=255)
    shipping_cost: Optional[float] = Field(None, ge=0)
    shipping_included: bool = False
    captured_at: Optional[datetime] = None
    valid_until: Optional[datetime] = None
    confidence_score: Optional[float] = Field(None, ge=0, le=1)
    data_quality: Optional[str] = Field(None, max_length=20)
    notes: Optional[str] = None
    raw_data: Optional[str] = None


class PriceSnapshotCreate(PriceSnapshotBase):
    """Schema for creating a price snapshot."""
    pass


class PriceSnapshotUpdate(BaseModel):
    """Schema for updating a price snapshot."""
    price: Optional[float] = Field(None, gt=0)
    currency: Optional[str] = Field(None, max_length=3)
    price_type: Optional[PriceType] = None
    quantity: Optional[int] = Field(None, gt=0)
    total_value: Optional[float] = Field(None, gt=0)
    source: Optional[PriceSource] = None
    source_url: Optional[str] = Field(None, max_length=500)
    source_reference: Optional[str] = Field(None, max_length=255)
    is_verified: Optional[bool] = None
    marketplace: Optional[str] = Field(None, max_length=100)
    seller_id: Optional[int] = None
    buyer_id: Optional[int] = None
    condition: Optional[str] = Field(None, max_length=50)
    grade: Optional[str] = Field(None, max_length=20)
    location: Optional[str] = Field(None, max_length=255)
    shipping_cost: Optional[float] = Field(None, ge=0)
    shipping_included: Optional[bool] = None
    captured_at: Optional[datetime] = None
    valid_until: Optional[datetime] = None
    confidence_score: Optional[float] = Field(None, ge=0, le=1)
    data_quality: Optional[str] = Field(None, max_length=20)
    notes: Optional[str] = None
    raw_data: Optional[str] = None


class PriceSnapshotResponse(PriceSnapshotBase, BaseSchema):
    """Schema for price snapshot response."""
    pass


class PriceSnapshotSummary(BaseModel):
    """Schema for price snapshot summary."""
    id: int
    listing_id: int
    price: float
    price_type: PriceType
    source: PriceSource
    captured_at: datetime
    is_verified: bool

    class Config:
        from_attributes = True