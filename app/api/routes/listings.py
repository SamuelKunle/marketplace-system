from fastapi import APIRouter, HTTPException, Query
from app.schemas.listing import ListingCreate, ListingResponse
from app.services.listing_service import ListingService

router = APIRouter()
service = ListingService()

@router.post("", response_model=ListingResponse)
async def create_listing(payload: ListingCreate):
    return service.create_listing(payload)

@router.get("/{listing_id}", response_model=ListingResponse)
async def get_listing(listing_id: str):
    listing = service.get_listing(listing_id)
    if not listing:
        raise HTTPException(status_code=404, detail="Listing not found")
    return listing

@router.get("", response_model=list[ListingResponse])
async def search_listings(
    q: str | None = Query(default=None),
    category: str | None = Query(default=None),
    location: str | None = Query(default=None),
    active_only: bool = Query(default=True),
):
    return service.search_listings(q=q, category=category, location=location, active_only=active_only)
