"""
Portfolio schemas.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from enum import Enum

from .base import BaseSchema


class PortfolioType(str, Enum):
    """Portfolio type enum."""
    PERSONAL = "personal"
    INVESTMENT = "investment"
    BUSINESS = "business"
    COLLECTION = "collection"


class PortfolioStatus(str, Enum):
    """Portfolio status enum."""
    ACTIVE = "active"
    INACTIVE = "inactive"
    ARCHIVED = "archived"
    DRAFT = "draft"


class PortfolioBase(BaseModel):
    """Base portfolio schema."""
    name: str = Field(..., max_length=255)
    description: Optional[str] = None
    portfolio_type: PortfolioType = PortfolioType.PERSONAL
    owner_id: int
    total_value: float = Field(default=0.0, ge=0)
    initial_investment: float = Field(default=0.0, ge=0)
    current_value: float = Field(default=0.0, ge=0)
    total_return: float = Field(default=0.0)
    percentage_return: float = Field(default=0.0)
    annualized_return: Optional[float] = None
    status: PortfolioStatus = PortfolioStatus.DRAFT
    is_public: bool = False
    target_allocation: Optional[str] = None
    rebalancing_threshold: float = Field(default=5.0, ge=0, le=100)
    inception_date: Optional[datetime] = None
    last_rebalance_date: Optional[datetime] = None
    tags: Optional[str] = None
    category: Optional[str] = Field(None, max_length=100)


class PortfolioCreate(PortfolioBase):
    """Schema for creating a portfolio."""
    pass


class PortfolioUpdate(BaseModel):
    """Schema for updating a portfolio."""
    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    portfolio_type: Optional[PortfolioType] = None
    total_value: Optional[float] = Field(None, ge=0)
    initial_investment: Optional[float] = Field(None, ge=0)
    current_value: Optional[float] = Field(None, ge=0)
    total_return: Optional[float] = None
    percentage_return: Optional[float] = None
    annualized_return: Optional[float] = None
    status: Optional[PortfolioStatus] = None
    is_public: Optional[bool] = None
    target_allocation: Optional[str] = None
    rebalancing_threshold: Optional[float] = Field(None, ge=0, le=100)
    inception_date: Optional[datetime] = None
    last_rebalance_date: Optional[datetime] = None
    tags: Optional[str] = None
    category: Optional[str] = Field(None, max_length=100)


class PortfolioResponse(PortfolioBase, BaseSchema):
    """Schema for portfolio response."""
    pass


class PortfolioSummary(BaseModel):
    """Schema for portfolio summary."""
    id: int
    name: str
    portfolio_type: PortfolioType
    total_value: float
    percentage_return: float
    status: PortfolioStatus
    is_public: bool

    class Config:
        from_attributes = True