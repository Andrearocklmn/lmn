#!/usr/bin/env python3
"""
Database seeding script for populating initial data.
Usage: python scripts/seed-db.py
"""
import os
import sys
from datetime import datetime, timedelta
from decimal import Decimal

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.core.database import SessionLocal, create_tables
from backend.models.listing import Listing, Condition, ListingStatus
from backend.models.market_history import MarketHistory, MarketEventType
from backend.models.grade_score import GradeScore, GradeProvider
from backend.models.price_snapshot import PriceSnapshot, PriceSource
from backend.models.trade import Trade, TradeStatus
from backend.models.portfolio import Portfolio


def seed_listings(session):
    """Seed sample listings data."""
    print("Seeding listings...")
    
    listings = [
        Listing(
            title="Vintage Comic Book",
            description="Rare 1960s comic book in excellent condition",
            sku="LIS001",
            condition=Condition.EXCELLENT,
            status=ListingStatus.ACTIVE,
            current_price=150.00,
            primary_image_url="https://example.com/comic.jpg",
            category="Collectibles",
            subcategory="Comics",
        ),
        Listing(
            title="Collectible Trading Card",
            description="Holographic Charizard from base set",
            sku="LIS002",
            condition=Condition.VERY_GOOD,
            status=ListingStatus.ACTIVE,
            current_price=2500.00,
            primary_image_url="https://example.com/card.jpg",
            category="Collectibles",
            subcategory="Trading Cards",
        ),
        Listing(
            title="Vintage Board Game",
            description="1970s Monopoly game with original pieces",
            sku="LIS003",
            condition=Condition.GOOD,
            status=ListingStatus.ACTIVE,
            current_price=75.00,
            primary_image_url="https://example.com/game.jpg",
            category="Games",
            subcategory="Board Games",
        ),
        Listing(
            title="Action Figure",
            description="Original Star Wars action figure, mint condition",
            sku="LIS004",
            condition=Condition.MINT,
            status=ListingStatus.ACTIVE,
            current_price=5000.00,
            primary_image_url="https://example.com/figure.jpg",
            category="Collectibles",
            subcategory="Action Figures",
        ),
    ]
    
    session.add_all(listings)
    session.commit()
    print(f"✓ Added {len(listings)} listings")
    return listings


def seed_market_history(session, listings):
    """Seed market history for listings."""
    print("Seeding market history...")
    
    market_events = []
    for listing in listings:
        for i in range(3):
            days_ago = 30 - (i * 10)
            market_events.append(
                MarketHistory(
                    listing_id=listing.id,
                    event_type=MarketEventType.PRICE_CHANGE,
                    previous_value=str(listing.current_price - (100 * (i + 1))),
                    current_value=str(listing.current_price - (100 * i)),
                    description=f"Price adjustment for {listing.title}",
                    event_date=datetime.utcnow() - timedelta(days=days_ago),
                )
            )
    
    session.add_all(market_events)
    session.commit()
    print(f"✓ Added {len(market_events)} market history events")


def seed_grade_scores(session, listings):
    """Seed grade scores for listings."""
    print("Seeding grade scores...")
    
    providers = [GradeProvider.PSA, GradeProvider.CGC, GradeProvider.SGC]
    grade_scores = []
    
    for listing in listings[:2]:  # Only for first two listings
        for provider in providers:
            grade_scores.append(
                GradeScore(
                    listing_id=listing.id,
                    provider=provider,
                    grade=Decimal(f"{8 + (listings.index(listing) % 2)}.5"),
                    certification_number=f"CERT{listing.id}{provider.value}",
                    grading_date=datetime.utcnow() - timedelta(days=60),
                    comments=f"Professionally graded by {provider.value}",
                )
            )
    
    session.add_all(grade_scores)
    session.commit()
    print(f"✓ Added {len(grade_scores)} grade scores")


def seed_price_snapshots(session, listings):
    """Seed price snapshots for listings."""
    print("Seeding price snapshots...")
    
    sources = [PriceSource.EBAY, PriceSource.AUCTION, PriceSource.RETAIL]
    snapshots = []
    
    for listing in listings:
        for source in sources:
            snapshots.append(
                PriceSnapshot(
                    listing_id=listing.id,
                    source=source,
                    price=listing.current_price * (0.9 + (sources.index(source) * 0.1)),
                    snapshot_date=datetime.utcnow(),
                    source_url=f"https://example.com/price/{listing.id}/{source.value}",
                )
            )
    
    session.add_all(snapshots)
    session.commit()
    print(f"✓ Added {len(snapshots)} price snapshots")


def seed_portfolios(session):
    """Seed sample portfolios."""
    print("Seeding portfolios...")
    
    portfolios = [
        Portfolio(
            name="Vintage Comics Collection",
            description="Personal collection of vintage comic books",
            owner_id="user_001",
            status="active",
        ),
        Portfolio(
            name="Trading Cards Investment",
            description="Investment portfolio focused on rare trading cards",
            owner_id="user_002",
            status="active",
        ),
        Portfolio(
            name="Collectible Games",
            description="Curated collection of vintage board games",
            owner_id="user_003",
            status="active",
        ),
    ]
    
    session.add_all(portfolios)
    session.commit()
    print(f"✓ Added {len(portfolios)} portfolios")


def seed_trades(session, listings):
    """Seed sample trades."""
    print("Seeding trades...")
    
    trades = [
        Trade(
            listing_id=listings[0].id,
            seller_id="user_001",
            buyer_id="user_004",
            price=listings[0].base_price,
            status=TradeStatus.COMPLETED,
            transaction_date=datetime.utcnow() - timedelta(days=15),
            completion_date=datetime.utcnow() - timedelta(days=14),
        ),
        Trade(
            listing_id=listings[1].id,
            seller_id="user_002",
            buyer_id="user_005",
            price=listings[1].base_price * Decimal("0.95"),
            status=TradeStatus.PENDING,
            transaction_date=datetime.utcnow() - timedelta(days=2),
        ),
    ]
    
    session.add_all(trades)
    session.commit()
    print(f"✓ Added {len(trades)} trades")


def main():
    """Run all seeding operations."""
    print("\n" + "="*50)
    print("Starting Database Seeding")
    print("="*50 + "\n")
    
    try:
        # Create tables if they don't exist
        create_tables()
        print("✓ Database tables created/verified\n")
        
        session = SessionLocal()
        
        # Check if data already exists
        existing_listings = session.query(Listing).count()
        if existing_listings > 0:
            print("⚠ Data already exists in database. Skipping seeding.")
            session.close()
            return
        
        # Run all seed functions
        listings = seed_listings(session)
        seed_market_history(session, listings)
        seed_grade_scores(session, listings)
        seed_price_snapshots(session, listings)
        seed_portfolios(session)
        seed_trades(session, listings)
        
        session.close()
        
        print("\n" + "="*50)
        print("✓ Database Seeding Complete!")
        print("="*50 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error during seeding: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
