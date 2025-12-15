"""
Base Pydantic schema.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class BaseSchema(BaseModel):
    """
    Base Pydantic schema with common fields.
    """
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Allows loading from SQLAlchemy models