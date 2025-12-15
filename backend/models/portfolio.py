"""
Portfolio model.
"""
from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional, List

from sqlalchemy import (
    Column, Integer, String, Float, DateTime, ForeignKey, Enum, Index, Text, Boolean
)
from sqlalchemy.orm import relationship

from .base import BaseModel


class PortfolioType(PyEnum):
    """Portfolio type enum."""
    PERSONAL = "personal"
    INVESTMENT = "investment"
    BUSINESS = "business"
    COLLECTION = "collection"


class PortfolioStatus(PyEnum):
    """Portfolio status enum."""
    ACTIVE = "active"
    INACTIVE = "inactive"
    ARCHIVED = "archived"
    DRAFT = "draft"


class Portfolio(BaseModel):
    """
    Portfolio model for user collections.
    """
    __tablename__ = "portfolios"
    
    # Portfolio details
    name = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    portfolio_type = Column(Enum(PortfolioType), default=PortfolioType.PERSONAL, index=True)
    
    # User relationship (placeholder - User model not implemented yet)
    owner_id = Column(Integer, nullable=False, index=True)
    
    # Portfolio statistics
    total_value = Column(Float, default=0.0, index=True)
    initial_investment = Column(Float, default=0.0)
    current_value = Column(Float, default=0.0)
    
    # Performance metrics
    total_return = Column(Float, default=0.0)
    percentage_return = Column(Float, default=0.0)
    annualized_return = Column(Float, nullable=True)
    
    # Status and metadata
    status = Column(Enum(PortfolioStatus), default=PortfolioStatus.DRAFT, index=True)
    is_public = Column(Boolean, default=False, index=True)
    
    # Configuration
    target_allocation = Column(Text, nullable=True)  # JSON string for target allocations
    rebalancing_threshold = Column(Float, default=5.0)  # Percentage threshold for rebalancing
    
    # Dates
    inception_date = Column(DateTime, nullable=True)
    last_rebalance_date = Column(DateTime, nullable=True)
    
    # Tags and categorization
    tags = Column(Text, nullable=True)  # Comma-separated tags
    category = Column(String(100), nullable=True, index=True)
    
    # Relationships (to be implemented when PortfolioItem model is added)
    # portfolio_items = relationship("PortfolioItem", back_populates="portfolio")
    
    def __repr__(self) -> str:
        return f"<Portfolio(id={self.id}, name='{self.name}', type='{self.portfolio_type}', value={self.total_value})>"


# Indexes
Index('ix_portfolio_owner_status', Portfolio.owner_id, Portfolio.status)
Index('ix_portfolio_type', Portfolio.portfolio_type, Portfolio.status)
Index('ix_portfolio_value', Portfolio.total_value)
Index('ix_portfolio_performance', Portfolio.percentage_return)
Index('ix_portfolio_category', Portfolio.category)