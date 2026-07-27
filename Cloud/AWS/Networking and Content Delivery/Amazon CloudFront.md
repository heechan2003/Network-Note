---
type: concept
domain: cloud
status: imported
aliases:
  - CloudFront
---

# Amazon CloudFront

Content Delivery network that moves data closer to users to reduce latency

- Used for Static images, videos, web APIs Mostly HTTP/HTTPS
 
## Operation

Edge Location: Small data centers scattered globally, where content is cached  
Origin: Source of files (S3 Bucket, EC2 instance, ALB, or even a non-AWS server)  
Distribution: Configuration created to tell CloudFront which Origin to use and how to behave

![[Attachments/Cloud/Amazon CloudFront/Exported image 20260724102329-0.png|GET beach.jpg?size300300 HTTP1.1 UserAgent Mozilla...]]  

## Caching

Based on Cache keys such as path, query strings, headers, and cookies depending on configuration
 
### TTL

Controls how long file stays at the edge location before CloudFront asks the origin for a new version

- Default 24 hrs
 
### Cache Invalidation

In case back-end origin updated and CloudFront doesn't have the new version

- Can Force an entire or partial cache refresh by performing CloudFront Invalidation

![[Attachments/Cloud/Amazon CloudFront/Exported image 20260724102330-1.png|Invalidate GET index.html index.html images CloudF...]]  

## Security

### OAC (Origin Access Control)

Modern and recommended supports all S3 buckets, regions and encrypted (SSE-KMS) objects

- Based on Identity / IAM policy
- Users access content only through CloudFront and not original buckets
 
### CloudFront Geo Restriction

### Restrict who can access your distribution / End user restriction
 
### Signed URL/Cookies

Signed controled access to private CloudFront Content

- Signed URL: One user, One file and only temporary access
- Signed Cookies: One user, many files and temporary access
 
### Field Level Encryption

Encrypt specific sensitive fields before forwarding request

- Protects sensitive data even from intermediate systems
- Additional protection over HTTPS