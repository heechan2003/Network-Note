---
type: concept
domain: networking
status: imported
aliases:
  - CDN
  - CDN (Content Distribution Network)
---

# Content Distribution Network (CDN)

Distributed servers closed to users, many small servers (e.g. Cloudflare, Akamai, Amazon)
 
Content Access Process

1. User clicks website
2. DNS resolves webiste.com and returns a CNAME pointing to CDN (ClodflareCDN.com)
3. CDN DNS maps request to closest CDN server
4. Content delivered to user over HTTP from CloudflareCDN.com
