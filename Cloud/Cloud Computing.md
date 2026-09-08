---
type: concept
domain: cloud
status: reviewed
---

# Cloud Computing
On-demand access to a shared pool of configurable computing resources. Cloud
services can be reached over public or private networks; “cloud” does not
necessarily mean traffic traverses the public Internet.

## Characteristics
| Characteristic         | Description                                                                                                                                |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| On-Demand Self-Service | A consumer can provision capabilities automatically without requiring human interaction with the provider for each request |
| Broad Network Access   | Service is available through standard network connections / accessed through many different devices                                        |
| Resource Pooling       | Customer request for service, Resources to fulfil that request are allocated from the shared pool                                          |
| Rapid Elasticity       | Capabilities can scale out and in quickly and can appear effectively unlimited to the consumer |
| Measured Service       | Usage is metered and reported; pricing is often usage-based but need not map one-to-one to every meter |
## Service Models
![[Attachments/Cloud/Cloud Computing/Exported image 20260724103110-0.png|SaaS PaaS laaS Hosted applicationsapps Development...]]
![[Attachments/Cloud/Cloud Computing/Exported image 20260724103112-1.png|OnPremises Infrastructure Platform Software as a S...]]

| Model                              | Definition                                            | Customers                                                                      | Example               |
| ---------------------------------- | ----------------------------------------------------- | ------------------------------------------------------------------------------ | --------------------- |
| IaaS (Infrastructure as a Service) | Provisioning compute, storage, and network resources  | Guest OS, applications, data, identities, configuration, and workload controls | Virtual machines      |
| PaaS (Platform as a Service)       | Provider manages the OS and underlying infrastructure | Application Code, Data                                                         | Frameworks, databases |
| SaaS (Software as a Service)       | Fully functional software delivered on the internet   | User accounts, end-user access                                                 | Gmail, M365           |
## Deployment Models
| Deployment Model | Description                                                                                                                                       |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Public Cloud    | Cloud infrastructure provisioned for open use and operated by a provider, such as AWS, Azure, or Google Cloud                                     |
| Private Cloud   | Cloud infrastructure provisioned for exclusive use by one organization; it can be on- or off-premises                                             |
| Hybrid Cloud    | Distinct cloud infrastructures connected to support data and application portability; it is not defined by placing all sensitive data in one side |
| Community cloud | Shared cloud infrastructure for organizations with similar goals                                                                                  |
## Benefits
|Benefit|Description|
|---|---|
|Cost|CapEx (Capital Expenses) of buying hardware and software, setting up data centers etc. are reduced|
|Global Scale|Deploy across supported geographic locations, subject to service availability, quotas, data residency, architecture, and cost|
|Speed|Services provided on demand|
|Productivity|Remove the need for time-consuming tasks / procuring physical servers, cabling, installing, updating Operating Systems|
|Reliability|Providers offer building blocks for backup and multi-site designs, but durability, availability, recovery, and testing remain architecture-dependent customer responsibilities|
|Testing|Testing and Development of applications that are primarily serviced on-premises|
|Isolation scenarios|Network segmentation and workload controls can separate public services from sensitive systems; they do not automatically prevent attacks or replace secure design|
## Connection to Cloud Resources
![[Attachments/Cloud/Cloud Computing/Exported image 20260724103117-2.png|Private WAN Service Provider Enterprise Network Cl...]]
