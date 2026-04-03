# How this project is put together

I wanted something that reads like a real marketplace backend without dragging in databases or secrets. Here’s how it’s layered.

## Listings

Everything revolves around a **listing**: title, description, category, location, optional price, seller label, status, timestamps. That’s enough to show how you’d grow toward richer metadata later.

## Categories (v1)

Three buckets, mostly to show typed categories and filters:

- `vehicles`
- `properties`
- `jobs`

## Search

Nothing fancy — substring match on title/description plus optional filters for category, location substring, and “active only.” The point is a clear place to swap in full-text search or indexing when you move past a demo.

## Flow

Routes stay thin; **ListingService** holds validation-adjacent rules and seeds a few rows on startup so `GET /listings` isn’t empty the first time you hit it. **ListingStore** is a dict-backed stand-in for a repository.

If you’re skimming this for an interview: the interesting bits are the schema boundaries, the service/store split, and the tests — not the in-memory dict.
