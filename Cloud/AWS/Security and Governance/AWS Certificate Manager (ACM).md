---
type: concept
domain: cloud
status: imported
aliases:
  - ACM
---

# AWS Certificate Manager (ACM)

Provision, Manage, and deploy TLS Certificates

![[Attachments/Cloud/AWS Certificate Manager (ACM)/Exported image 20260724102623-0.png|ACM cates 8 es Sc HTTPS provision and maintain TLS...]]  

## ACM Certificates

### Public Certificates

Securing public-facing websited and APIs on the internet
 
**Validation**  
Prove that you own a domain before issuing public certifciate

- DNS validation
- Email Validation
 
**Importing Public Cert**

![[Attachments/Cloud/AWS Certificate Manager (ACM)/Exported image 20260724102625-1.png|ACM ACM Events Daily Certificate Expiry Lambda Rul...]]

Generate Certicate outside of ACM and import
 
### Private Certificates

Securing internal resources, services, and users within private network
 
## Integration

### ELB

![[Attachments/Cloud/AWS Certificate Manager (ACM)/Exported image 20260724102630-2.png|Application Load Balancer With HTTP HTTPS redirect...]]  

### Amazon API Gateway

![[Attachments/Cloud/AWS Certificate Manager (ACM)/Exported image 20260724102631-3.png|useast1 linked certificate CloudFront ACM API Gate...]]

Create a Custom Domain name in API gateway