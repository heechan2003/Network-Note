---
type: concept
domain: cloud
status: reviewed
aliases:
  - ACM
sources:
  - https://docs.aws.amazon.com/acm/latest/userguide/acm-public-certificates.html
  - https://docs.aws.amazon.com/acm/latest/userguide/acm-exportable-certificates.html
  - https://docs.aws.amazon.com/acm/latest/userguide/check-certificate-renewal-status.html
---

# AWS Certificate Manager (ACM)

AWS Certificate Manager provisions, manages, renews, and deploys supported
public and private TLS certificates.

![[Attachments/Cloud/AWS Certificate Manager (ACM)/Exported image 20260724102623-0.png|ACM cates 8 es Sc HTTPS provision and maintain TLS...]]

## ACM Certificates

### Public Certificates

Publicly trusted certificates for internet-facing domains and APIs.

**Validation**
Prove control of every requested domain before certificate issuance.

- DNS validation (recommended)
- Email validation

ACM attempts managed renewal for eligible ACM-issued certificates, but domain
validation and eligibility must remain in place. Monitor renewal status rather
than assuming renewal will always succeed.

**Imported and exportable certificates**

![[Attachments/Cloud/AWS Certificate Manager (ACM)/Exported image 20260724102625-1.png|ACM ACM Events Daily Certificate Expiry Lambda Rul...]]

- Certificates generated elsewhere can be imported, but ACM does not renew
  imported certificates.
- Public ACM certificates created with export enabled can be exported with
  their private key. Certificates created before June 17, 2025 cannot be made
  exportable; request a new exportable certificate instead.
- Exported certificates renew in ACM, but customers must securely deploy each
  renewed certificate to external infrastructure.

### Private Certificates

Private certificates require AWS Private CA or another private CA. Private CA
has separate lifecycle, trust-distribution, and pricing considerations.

## Integration

### ELB

![[Attachments/Cloud/AWS Certificate Manager (ACM)/Exported image 20260724102630-2.png|Application Load Balancer With HTTP HTTPS redirect...]]

The certificate must be in the same Region as the load balancer.

### Amazon API Gateway

![[Attachments/Cloud/AWS Certificate Manager (ACM)/Exported image 20260724102631-3.png|useast1 linked certificate CloudFront ACM API Gate...]]

Create a custom domain name in API Gateway and use a certificate in the Region
required by the endpoint type. CloudFront distributions require the ACM
certificate in `us-east-1`.
