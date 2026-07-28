---
type: concept
domain: cloud
status: imported
aliases:
  - CloudFront
sources:
  - https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesCacheBehavior.html
  - https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html
  - https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-choosing-signed-urls-cookies.html
---

# Amazon CloudFront

Content delivery network (CDN) that serves cached or proxied content through
edge locations to reduce latency and origin load.

- Commonly used for static assets, video, websites, and HTTP-based APIs

## Operation

Edge location: Point of presence where CloudFront can cache and serve content
Origin: Source such as an S3 bucket, load balancer, API endpoint, or custom
HTTP server
Distribution: Configuration that maps cache behaviors to origins and defines
viewer, cache, origin-request, and security behavior

![[Attachments/Cloud/Amazon CloudFront/Exported image 20260724102329-0.png|GET beach.jpg?size300300 HTTP1.1 UserAgent Mozilla...]]

## Caching

The cache key always includes the path and can include selected query strings,
headers, and cookies according to the cache policy.

### TTL

Controls how long an object remains fresh before CloudFront revalidates or
fetches it from the origin.

- A legacy cache behavior's default TTL is 86,400 seconds when the origin does
  not provide applicable cache headers, but cache policies and origin
  `Cache-Control` or `Expires` headers can change the effective TTL

### Cache Invalidation

Removes selected cached object paths before their normal expiry.

- Prefer versioned object names for routine releases; invalidations are useful
  when a path must be refreshed in place and are subject to quotas and pricing

![[Attachments/Cloud/Amazon CloudFront/Exported image 20260724102330-1.png|Invalidate GET index.html index.html images CloudF...]]

## Security

### OAC (Origin Access Control)

Recommended way to authorize CloudFront requests to a regular S3 bucket origin.

- Supports all S3 Regions, SSE-KMS objects, and dynamic S3 requests when
  permissions are configured
- Uses signed origin requests and an S3 bucket policy scoped to the distribution
- Does not work with an S3 website endpoint, which must be configured as a
  custom origin and remains subject to website-endpoint access behavior

### CloudFront Geographic Restrictions

An allow list or block list can restrict countries from which CloudFront serves
the distribution. It is not user authentication and IP geolocation is not
perfect.

### Signed URL/Cookies

Signed URLs and cookies authorize time-limited access to private CloudFront
content under a canned or custom policy.

- Signed URL: Commonly used for an individual restricted resource or for
  clients that do not support cookies; custom policies can use wildcards
- Signed cookies: Commonly used for access to multiple restricted resources
  without changing their URLs
- A URL or cookie can be copied until it expires unless the custom policy also
  limits source IP addresses; it is not intrinsically bound to one user

### Field Level Encryption

Encrypts selected form fields at the edge with a configured public key before
CloudFront forwards the request.

- Only a holder of the matching private key can decrypt those fields
- It supplements TLS and careful log/application handling; it does not encrypt
  arbitrary request data automatically
