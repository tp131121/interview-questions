# System Design: Load Balancing

## Q1. What does a load balancer do, and how does it pick a server?

A load balancer sits in front of a pool of servers and spreads incoming requests across them so no single server is overwhelmed. Common strategies:

- **Round robin:** each request goes to the next server in turn. Simple and fair when servers are equal.
- **Least connections:** send to the server with the fewest active connections. Better when requests take different amounts of time.
- **Weighted round robin:** give more traffic to more powerful servers.
- **IP hash:** hash the client's IP so the same client usually reaches the same server (useful for stateful sessions).

Layer 4 load balancers work on IP/port (fast, no knowledge of the request), while Layer 7 balancers understand HTTP and can route by URL, header, or cookie.

## Q2. What are health checks and sticky sessions?

**Health checks** are periodic probes (e.g. `GET /health`) the load balancer sends to each server. If a server stops responding or returns errors, it is removed from the pool until it recovers, so users never get sent to a dead server. Without health checks, a load balancer would keep sending traffic to a crashed machine.

**Sticky sessions** (session affinity) pin a user to the same server for the duration of their session, usually with a cookie. They are needed when session state lives in server memory. The better design is to move session state into a shared store (Redis) or use stateless tokens (JWT), so any server can handle any request and sticky sessions are unnecessary.
