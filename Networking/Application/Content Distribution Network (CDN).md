---
type: concept
domain: networking
status: imported
aliases:
  - CDN
  - CDN (Content Distribution Network)
---

# Content Distribution Network (CDN)

A content delivery network uses distributed edge locations to serve or relay
content closer to users and reduce latency or origin load.
 
Content Access Process

1. A client requests a site's hostname
2. DNS and/or anycast routing directs the client toward an appropriate CDN edge
3. Edge selection can consider geography, network conditions, capacity,
   policy, and cached content—not simply physical distance
4. The edge serves cached content or retrieves it from the origin while
   preserving the requested application hostname
