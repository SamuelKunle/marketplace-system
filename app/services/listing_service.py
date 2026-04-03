from uuid import uuid4
from datetime import datetime, UTC
from app.schemas.listing import ListingCreate, ListingResponse
from app.store.listing_store import ListingStore

class ListingService:
    def __init__(self):
        self.store = ListingStore()
        self._seed_data()

    def _seed_data(self):
        # Skip if something already landed in the store (e.g. tests mutating state).
        if self.store.all():
            return

        samples = [
            ListingResponse(
                id=str(uuid4()),
                title="Toyota Corolla 2018",
                description="Clean used sedan in strong condition.",
                category="vehicles",
                location="Lagos",
                price=9500,
                currency="USD",
                seller_name="Jara Cars",
                status="active",
                created_at=datetime.now(UTC),
            ),
            ListingResponse(
                id=str(uuid4()),
                title="2-Bedroom Apartment",
                description="Modern apartment in a central district.",
                category="properties",
                location="Abuja",
                price=35000,
                currency="USD",
                seller_name="Urban Homes",
                status="active",
                created_at=datetime.now(UTC),
            ),
            ListingResponse(
                id=str(uuid4()),
                title="Frontend Engineer",
                description="Hiring React developer for product team.",
                category="jobs",
                location="Remote",
                price=None,
                currency="USD",
                seller_name="Tech Talent",
                status="active",
                created_at=datetime.now(UTC),
            ),
        ]
        for item in samples:
            self.store.save(item)

    def create_listing(self, payload: ListingCreate) -> ListingResponse:
        listing = ListingResponse(
            id=str(uuid4()),
            title=payload.title,
            description=payload.description,
            category=payload.category,
            location=payload.location,
            price=payload.price,
            currency=payload.currency,
            seller_name=payload.seller_name,
            status="active",
            created_at=datetime.now(UTC),
        )
        return self.store.save(listing)

    def get_listing(self, listing_id: str) -> ListingResponse | None:
        return self.store.get(listing_id)

    def search_listings(
        self,
        q: str | None = None,
        category: str | None = None,
        location: str | None = None,
        active_only: bool = True,
    ) -> list[ListingResponse]:
        items = self.store.all()

        if active_only:
            items = [item for item in items if item.status == "active"]

        if category:
            items = [item for item in items if item.category == category]

        if location:
            location_lower = location.lower()
            items = [item for item in items if location_lower in item.location.lower()]

        if q:
            q_lower = q.lower()
            items = [
                item for item in items
                if q_lower in item.title.lower() or q_lower in item.description.lower()
            ]

        return items
