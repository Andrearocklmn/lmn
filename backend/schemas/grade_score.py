"""
Grade score schemas.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from enum import Enum

from .base import BaseSchema


class GradeStandard(str, Enum):
    """Grade standard enum."""
    PSA = "PSA"
    BECKETT = "BECKETT"
    COMC = "COMC"
    SGC = "SGC"
    PSA_DGS = "PSA_DGS"
    CUSTOM = "custom"


class GradeScoreBase(BaseModel):
    """Base grade score schema."""
    listing_id: int
    grade: str = Field(..., max_length=20)
    grade_numeric: Optional[float] = Field(None, ge=0, le=10)
    standard: GradeStandard
    grading_organization: str = Field(..., max_length=100)
    certificate_number: Optional[str] = Field(None, max_length=100)
    centering: Optional[float] = Field(None, ge=0, le=10)
    corners: Optional[float] = Field(None, ge=0, le=10)
    edges: Optional[float] = Field(None, ge=0, le=10)
    surface: Optional[float] = Field(None, ge=0, le=10)
    assessor: Optional[str] = Field(None, max_length=100)
    assessment_date: Optional[datetime] = None
    verification_url: Optional[str] = Field(None, max_length=500)
    notes: Optional[str] = None
    is_verified: bool = False


class GradeScoreCreate(GradeScoreBase):
    """Schema for creating grade score."""
    pass


class GradeScoreUpdate(BaseModel):
    """Schema for updating grade score."""
    grade: Optional[str] = Field(None, max_length=20)
    grade_numeric: Optional[float] = Field(None, ge=0, le=10)
    standard: Optional[GradeStandard] = None
    grading_organization: Optional[str] = Field(None, max_length=100)
    certificate_number: Optional[str] = Field(None, max_length=100)
    centering: Optional[float] = Field(None, ge=0, le=10)
    corners: Optional[float] = Field(None, ge=0, le=10)
    edges: Optional[float] = Field(None, ge=0, le=10)
    surface: Optional[float] = Field(None, ge=0, le=10)
    assessor: Optional[str] = Field(None, max_length=100)
    assessment_date: Optional[datetime] = None
    verification_url: Optional[str] = Field(None, max_length=500)
    notes: Optional[str] = None
    is_verified: Optional[bool] = None


class GradeScoreResponse(GradeScoreBase, BaseSchema):
    """Schema for grade score response."""
    pass


class GradeScoreSummary(BaseModel):
    """Schema for grade score summary."""
    id: int
    listing_id: int
    grade: str
    standard: GradeStandard
    is_verified: bool

    class Config:
        from_attributes = True