"""
Listing service for business logic.
"""
from typing import List, Optional
from sqlalchemy.orm import Session

from ..models import Listing
from ..models.listing import ListingStatus
from ..schemas.listing import ListingCreate, ListingUpdate, ListingResponse
from ..core.database import get_db


class ListingService:
    """
    Service for listing-related business logic.
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_listing(self, listing_data: ListingCreate) -> Listing:
        """
        Create a new listing.
        """
        listing = Listing(**listing_data.dict())
        self.db.add(listing)
        self.db.commit()
        self.db.refresh(listing)
        return listing
    
    def get_listing(self, listing_id: int) -> Optional[Listing]:
        """
        Get listing by ID.
        """
        return self.db.query(Listing).filter(Listing.id == listing_id).first()
    
    def get_listings(
        self, 
        skip: int = 0, 
        limit: int = 100,
        status: Optional[ListingStatus] = None,
        is_active: Optional[bool] = None
    ) -> List[Listing]:
        """
        Get listings with optional filtering.
        """
        query = self.db.query(Listing)
        
        if status:
            query = query.filter(Listing.status == status)
        if is_active is not None:
            query = query.filter(Listing.is_active == is_active)
        
        return query.offset(skip).limit(limit).all()
    
    def update_listing(self, listing_id: int, listing_data: ListingUpdate) -> Optional[Listing]:
        """
        Update an existing listing.
        """
        listing = self.get_listing(listing_id)
        if not listing:
            return None
        
        update_data = listing_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(listing, field, value)
        
        self.db.commit()
        self.db.refresh(listing)
        return listing
    
    def delete_listing(self, listing_id: int) -> bool:
        """
        Delete a listing.
        """
        listing = self.get_listing(listing_id)
        if not listing:
            return False
        
        self.db.delete(listing)
        self.db.commit()
        return True