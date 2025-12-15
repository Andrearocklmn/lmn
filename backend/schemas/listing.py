"""
Listing schemas.
"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field
from enum import Enum

from .base import BaseSchema


class ListingStatus(str, Enum):
    """Listing status enum."""
    ACTIVE = "active"
    PENDING = "pending"
    SOLD = "sold"
    CANCELLED = "cancelled"
    DRAFT = "draft"


class Condition(str, Enum):
    """Item condition enum."""
    MINT = "mint"
    NEAR_MINT = "near_mint"
    EXCELLENT = "excellent"
    VERY_GOOD = "very_good"
    GOOD = "good"
    FAIR = "fair"
    POOR = "poor"


class ListingBase(BaseModel):
    """Base listing schema."""
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    category: Optional[str] = Field(None, max_length=100)
    subcategory: Optional[str] = Field(None, max_length=100)
    brand: Optional[str] = Field(None, max_length=100)
    model: Optional[str] = Field(None, max_length=100)
    condition: Condition
    sku: Optional[str] = Field(None, max_length=100)
    barcode: Optional[str] = Field(None, max_length=100)
    current_price: float = Field(..., gt=0)
    starting_price: Optional[float] = Field(None, gt=0)
    buy_now_price: Optional[float] = Field(None, gt=0)
    status: ListingStatus = ListingStatus.DRAFT
    is_active: bool = True
    primary_image_url: Optional[str] = Field(None, max_length=500)


class ListingCreate(ListingBase):
    """Schema for creating a listing."""
    pass


class ListingUpdate(BaseModel):
    """Schema for updating a listing."""
    title: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    category: Optional[str] = Field(None, max_length=100)
    subcategory: Optional[str] = Field(None, max_length=100)
    brand: Optional[str] = Field(None, max_length=100)
    model: Optional[str] = Field(None, max_length=100)
    condition: Optional[Condition] = None
    sku: Optional[str] = Field(None, max_length=100)
    barcode: Optional[str] = Field(None, max_length=100)
    current_price: Optional[float] = Field(None, gt=0)
    starting_price: Optional[float] = Field(None, gt=0)
    buy_now_price: Optional[float] = Field(None, gt=0)
    status: Optional[ListingStatus] = None
    is_active: Optional[bool] = None
    primary_image_url: Optional[str] = Field(None, max_length=500)


class ListingResponse(ListingBase, BaseSchema):
    """Schema for listing response."""
    pass


class ListingSummary(BaseModel):
    """Schema for listing summary."""
    id: int
    title: str
    current_price: float
    condition: Condition
    status: ListingStatus
    is_active: bool
    primary_image_url: Optional[str] = None

    class Config:
        from_attributes = True