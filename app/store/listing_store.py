from app.schemas.listing import ListingResponse

class ListingStore:
    def __init__(self):
        self._items: dict[str, ListingResponse] = {}

    def save(self, listing: ListingResponse) -> ListingResponse:
        self._items[listing.id] = listing
        return listing

    def get(self, listing_id: str) -> ListingResponse | None:
        return self._items.get(listing_id)

    def all(self) -> list[ListingResponse]:
        return list(self._items.values())
