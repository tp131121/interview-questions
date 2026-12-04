# System Design: Database Scaling

## Q1. How do you scale a database that has outgrown a single server?

Start with the cheap wins, then split:

1. **Read replicas:** send reads to replicas and writes to the primary. This scales reads, but replicas lag behind the primary (eventual consistency).
2. **Caching:** put a cache in front of hot reads.
3. **Vertical scaling:** a bigger machine — simple, but it has a hard limit.
4. **Sharding (horizontal partitioning):** split rows across servers by a shard key, e.g. `user_id % N`. This scales reads and writes, but cross-shard queries and rebalancing become hard.
5. **Denormalisation / NoSQL:** when the data model fits (e.g. a feed), a document or wide-column store can be simpler than sharding a relational database.

Always ask which dimension is the bottleneck — reads, writes, or storage — before choosing.

## Q2. Explain the CAP theorem

In a distributed system you can only guarantee two of three properties at once when a network partition happens:

- **Consistency:** every read sees the latest write.
- **Availability:** every request gets a response (even if it is not the latest data).
- **Partition tolerance:** the system keeps working when nodes can't talk to each other.

Because partitions do happen in real networks, you really choose between consistency and availability during a partition. A bank ledger chooses consistency (reject the write rather than risk a wrong balance); a social-media feed chooses availability (show a slightly stale feed rather than an error page). In normal operation, when there is no partition, you can have both.
