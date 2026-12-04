# System Design: URL Shortener

## Q1. Design a URL shortener like bit.ly. What are the core components?

Requirements: given a long URL, return a short URL; visiting the short URL redirects to the long one. Target ~100M URLs a day, read-heavy.

Core components:

1. **API:** `POST /shorten` (long URL → short code), `GET /{code}` (302 redirect to the long URL).
2. **ID generation:** encode a counter in base 62 (`a-z`, `A-Z`, `0-9`). Six characters give 62⁶ ≈ 57 billion codes. Use a distributed ID generator (or a database auto-increment) so servers don't collide.
3. **Storage:** a key-value store (e.g. Redis for hot reads + a relational/NoSQL store for durability) mapping code → long URL, plus a creation time and owner.
4. **Cache:** cache popular mappings in memory — reads dominate, and a cache miss falls back to the database.

## Q2. How do you handle collisions and custom short URLs?

For generated codes, collisions are rare if IDs come from a single counter, but if you hash the URL instead, check whether the code already exists and retry with a salt on collision. Never silently return someone else's link.

For custom aliases (`/my-link`), check uniqueness at write time with a unique constraint in the database, return a 409 Conflict if it is taken, and reserve a blocklist for system paths (`/admin`, `/api`, `/login`) so a custom alias can't shadow a real route. Rate-limit creation per user to prevent abuse.
