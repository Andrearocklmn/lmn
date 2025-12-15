"""
Grade score model.
"""
from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional

from sqlalchemy import (
    Column, Integer, String, Float, DateTime, ForeignKey, Enum, Index, Text, Boolean
)
from sqlalchemy.orm import relationship

from .base import BaseModel


class GradeStandard(PyEnum):
    """Grade standard enum."""
    PSA = "PSA"
    BECKETT = "BECKETT"
    COMC = "COMC"
    SGC = "SGC"
    PSA_DGS = "PSA_DGS"
    CUSTOM = "custom"


class GradeScore(BaseModel):
    """
    Grade score model for items.
    """
    __tablename__ = "grade_scores"
    
    # Foreign keys
    listing_id = Column(Integer, ForeignKey("listings.id"), nullable=False, index=True)
    
    # Grade information
    grade = Column(String(20), nullable=False, index=True)  # e.g., "MINT", "10", "9.5"
    grade_numeric = Column(Float, nullable=True, index=True)  # Numeric equivalent
    
    # Standard and grading organization
    standard = Column(Enum(GradeStandard), nullable=False, index=True)
    grading_organization = Column(String(100), nullable=False)
    certificate_number = Column(String(100), nullable=True, unique=True, index=True)
    
    # Subgrades for detailed scoring
    centering = Column(Float, nullable=True)
    corners = Column(Float, nullable=True)
    edges = Column(Float, nullable=True)
    surface = Column(Float, nullable=True)
    
    # Assessment details
    assessor = Column(String(100), nullable=True)
    assessment_date = Column(DateTime, nullable=True)
    verification_url = Column(String(500), nullable=True)
    
    # Metadata
    notes = Column(Text, nullable=True)
    is_verified = Column(Boolean, default=False, index=True)
    
    # Relationships
    listing = relationship("Listing")
    
    def __repr__(self) -> str:
        return f"<GradeScore(id={self.id}, listing_id={self.listing_id}, grade='{self.grade}', standard='{self.standard}')>"


# Indexes
Index('ix_grade_score_listing_standard', GradeScore.listing_id, GradeScore.standard)
Index('ix_grade_score_grade', GradeScore.grade, GradeScore.grade_numeric)
Index('ix_grade_score_certificate', GradeScore.certificate_number)
Index('ix_grade_score_verified', GradeScore.is_verified)