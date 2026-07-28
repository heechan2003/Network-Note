---
type: concept
domain: cloud
status: reviewed
aliases:
  - S3
  - Simple Storage Service
sources:
  - https://docs.aws.amazon.com/AmazonS3/latest/userguide/
  - https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html
  - https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance-design-patterns.html
  - https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html
  - https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html
  - https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html
  - https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazons3-ol-change.html
---

# Amazon Simple Storage Service (S3)

Amazon S3 is a regional object-storage service designed for high durability,
elastic scale, and API-based access.

- General purpose buckets can host static websites. S3 website endpoints
  support HTTP only; use CloudFront or another HTTPS-capable front end when TLS
  is required.

## Use Cases

- Backup and Storage
- Disaster Recovery
- Archive
- Hybrid Cloud Storage
- Application hosting
- Media Hosting
- Data Lakes & Big data analytics
- Software Delivery
- Static Website

## Performance

S3 automatically scales in response to sustained request rates. A workload can
achieve at least 3,500 `PUT`/`COPY`/`POST`/`DELETE` or 5,500 `GET`/`HEAD`
requests per second per partitioned prefix, and can scale further across
prefixes.

- Scaling to a new request rate is gradual, so clients should retry transient
  `503 Slow Down` responses with backoff.

**Multipart upload:** AWS recommends considering multipart upload at about
100 MB. A single `PUT` supports at most 5 GB, so larger objects must use
multipart upload; the current maximum object size is 50 TB.

- Parts can upload independently and in parallel, and failed parts can be
  retried without restarting the whole upload.

**S3 Transfer Acceleration:** routes transfers through AWS edge locations and
the AWS backbone; benchmark it because benefit and cost depend on network path.
**S3 byte-range fetches:** parallelize downloads by requesting byte ranges and
retry only failed ranges.
**S3 Select:** filters a supported object's data with SQL, but is no longer
available to new customers. Existing customers can continue using it.

## Buckets

Buckets contain objects. General purpose buckets use a flat key namespace;
console “folders” are key prefixes, not directories.

- A bucket is created in one Region and its Region cannot later be changed.

### Naming

**Shared global namespace:** a general purpose bucket name is globally unique
across accounts and Regions within an AWS partition.
**Account regional namespace:** an optional current namespace appends the AWS
account ID, Region, and `-an`, reserving ownership to that account and allowing
the chosen prefix to be reused across Regions.

General purpose names are 3–63 characters, use lowercase letters, digits,
periods, and hyphens, and must start and end with a letter or digit. Additional
reserved prefixes and suffixes apply; consult the naming rules before
generating names.

### Versioning

Version files in Amazon S3

- Enabled at bucket level
- Overwriting the same key creates another version.
- Protect against unintended deletes, easy rollback to previous versions
- Objects created before versioning have a `null` version ID; later writes
  create version IDs.

![[Attachments/Cloud/Amazon S3/Exported image 20260724102703-0.png|User upload S3 Bucket mybucket Version 1 Version 2...]]

### Replication (CRR & SRR)

Must enable versioning in source and destination buckets

- Cross Region Replication or Same Region Replication
- Buckets can be in different AWS accounts
- Replication is asynchronous. Existing objects require explicit replication,
  such as S3 Batch Replication, if they predate the rule.

![[Attachments/Cloud/Amazon S3/Exported image 20260724102705-1.png|S3 Bucket euwest1 asynchronous replication S3 Buck...]]

### Requester Pays

The requester instead of the bucket owner pays the cost of the request and the data download from the bucket

- Requester must be authenticated in AWS
- Helpful to share large datasets

![[Attachments/Cloud/Amazon S3/Exported image 20260724102709-2.png|Standard Bucket Owner Owner Requester Storage Cost...]]

### Event Notification

Deliver event notifications to different services

- e.g. S3:ObjectCreated, S3:ObjectRemoved...
- Native destinations include Lambda, SNS, and SQS; S3 can also send all bucket
  events to EventBridge.
- Destination resource policies or Lambda permissions must authorize S3.
- Delivery is asynchronous and at least once; consumers must tolerate duplicate
  and out-of-order notifications.

![[Attachments/Cloud/Amazon S3/Exported image 20260724102711-3.png|events All events rules Over 18 AWS services as de...]]

**Amazon EventBridge:** can add routing, filtering, archive, and replay, but
consumers should still be idempotent.

## Objects

Object values are content of the body

- Objects have a key, which is the complete identifier within the bucket.
- Maximum object size is 50 TB.
- Metadata (List of text key / value pairs - system or user metadata)
- Tags (Unicode Key / Value pair - up to 10) - useful for security / lifecycle
- Version ID (if versioning is enabled)

### Key

Composed of prefix + object name

![[Attachments/Cloud/Amazon S3/Exported image 20260724102712-4.png|s3mybucketmy_folderIanother_foldermy_file.txt]]

### Batch Operations

Perform managed bulk operations on existing S3 objects from a manifest.

- A job defines the object list, action, and optional parameters; it is not a
  single ordinary object API request.

![[Attachments/Cloud/Amazon S3/Exported image 20260724102714-5.png|S3 Inventory Objects List Report Athena filter fil...]]

S3 Inventory: Scheduled reports of objects and metadata in a bucket
Use S3 Inventory to get object list and use Athena to query and filter objects (ready for batch operation)

## Storage Lens

Analyze and optimize S3 storage across accounts and an AWS organization.

- Discover anomalies, identify cost efficiencies and apply data protection best practices
- Aggregate data for an organization, accounts, Regions, buckets, or prefixes
- Configured to export metrics daily to an S3 bucket (CSV, Parquet)

![[Attachments/Cloud/Amazon S3/Exported image 20260724102715-6.png|Organization Summary Insights Accounts Data Protec...]]

### Default Dashboard

Visualize summarized insights and trends for both free and advanced metrics

- Multi-region and multi-account data

### Metrics

Summary Metrics: general insight to S3 storage, identify fastest-growing buckets and prefixes
Cost-Optimization Metrics: Provide insights to manage and optimize storage costs
Data-Protection Metrics: Provide insights for data protection features
Access-management Metrics: Provide insights for S3 object ownership
Event Metrics: Insight for S3 Event Notification
Performance Metrics: Insight for S3 Transfer Acceleration
Activity Metrics: Insights about how storage is requested
Detailed Status Code Metrics: Insight for HTTP Status Codes

### Options

Free metrics

- A default dashboard is available without advanced-metrics charges.
- Metric counts, dimensions, and history vary by dashboard and evolve over
  time; consult the current Storage Lens documentation.

Advanced Metrics and Recommendations

- Advanced metrics, recommendations, CloudWatch publishing, and prefix
  aggregation are paid options.

## Storage Classes

**Standard**
General purpose

- 99.99 availability
- Used for frequently accessed data
- Low latency and high throughput
- Designed to sustain loss of data in two facilities.

**Infrequent Access**
For data less frequently accessed, requires rapid access when needed

- Standard-IA is multi-AZ with 99.9% designed availability; One Zone-IA stores
  data in one Availability Zone with 99.5% designed availability.
- Both have retrieval charges and 30-day minimum storage duration charges.

**Glacier Storage**
Low-cost object storage meant for archiving/backup

- Glacier Instant Retrieval provides millisecond access and has a 90-day
  minimum storage duration.
- Glacier Flexible Retrieval requires a restore. Expedited, Standard, and Bulk
  retrievals trade cost for times ranging from minutes to hours; it has a
  90-day minimum.
- Glacier Deep Archive requires a restore and has Standard and Bulk retrieval
  options measured in hours; it has a 180-day minimum.

**Intelligent Tiering**
Moves objects automatically between Access Tiers based on Usage

- Small monthly monitoring and auto-tiering fee
- No retrieval charges for access tiers. Optional Archive Access and Deep
  Archive Access tiers require restore before access.

**Express One Zone**
High performance, single availability Zone storage class

- Objects stored in a directory bucket (Bucket in a single AZ)
- Provides single-digit-millisecond access for latency-sensitive applications.
- Co-locate storage and compute in the same Availability Zone and design for
  that zone's failure domain.

### Lifecycle Rules

![[Attachments/Cloud/Amazon S3/Exported image 20260724102717-7.png|Standard Standard IA Intelligent Tiering OneZone I...]]

**Transition actions:** configure objects to move to another storage class.
**Expiration actions:** expire current or noncurrent versions according to the
rule.

**S3 Analytics:** Helps decide to transition object to right storage class

- Recommendations for Standard and Standard IA
- Report update daily

## Security

User-Based

- IAM policies define which API operations an identity can call.

Resource-Based

- Bucket Policies: Bucket wide rules from the S3 console - allows cross account
- Object ACLs provide legacy per-object grants.
- Bucket ACLs provide legacy bucket grants. For modern buckets, prefer
  Bucket owner enforced Object Ownership with ACLs disabled.

### S3 Bucket Policies

- Grant public access to bucket
- Require a particular server-side encryption mode or KMS key at upload
- Grant access to another account (Cross Account)
- Deny non-TLS requests with the `aws:SecureTransport` condition

Bucket policies authorize or deny requests; they do not overwrite the bucket's
default encryption configuration.

**Components**
JSON based
Resources: Buckets and objects
Effect: Allow/Deny
Actions: Set of API to Allow or Deny
Principal: The Account or user to apply the policy to

### Access Scenarios

Public Access

- Block Public Access: Account or bucket-level controls to prevent public S3 Access

![[Attachments/Cloud/Amazon S3/Exported image 20260724102718-8.png|S3 Bucket Policy X Allows Public Access Anonymous ...]]

EC2 Instance Access

![[Attachments/Cloud/Amazon S3/Exported image 20260724102722-9.png|V EC2 Instance Role IAM permissions X EC2 Instance...]]

User Access

![[Attachments/Cloud/Amazon S3/Exported image 20260724102724-10.png|IAM Policy X IAM User S3 Bucket]]

Cross Account access

![[Attachments/Cloud/Amazon S3/Exported image 20260724102725-11.png|S3 Bucket Policy X Allows CrossAccount IAM User Ot...]]

### S3 Encryptions

**SSE-S3 (Server Side Encryption - S3)**
Encryption using keys handled, managed and owned by AWS

- Object is encrypted server-side
- Encryption type AES256
- Since January 2023, SSE-S3 is the base-level default for every S3 bucket and
  all new uploads. Changing default encryption does not retroactively re-encrypt
  existing objects.
- Header: `x-amz-server-side-encryption: AES256`

![[Attachments/Cloud/Amazon S3/Exported image 20260724102726-12.png|Amazon S3 Object upload HTTPS Header Encryption Us...]]

**SSE-KMS (Server Side Encryption Key Management Service)**
Encryption using keys managed through AWS KMS.

- KMS advantages: user control + audit key usage using CloudTrail
- Object is encrypted server side
- KMS request quotas and permissions can affect request throughput and access.
- Header: `x-amz-server-side-encryption: aws:kms`

![[Attachments/Cloud/Amazon S3/Exported image 20260724102728-13.png|Amazon S3 Object upload HTTPS Header Encryption Us...]]

**SSE-C (Server Side Encryption Customer Provided Key)**
Encryption using keys fully managed by customers outside of AWS

- Amazon S3 does not store the customer-provided encryption key.
- HTTPS must be used. As of April 2026, SSE-C is disabled for new general
  purpose buckets unless it is deliberately enabled.

![[Attachments/Cloud/Amazon S3/Exported image 20260724102730-14.png|Amazon S3 Object 8 upload HTTPS ONLY Encryption Us...]]

**Client-Side Encryption**
Use Client libraries such as Amazon S3 Client-Side Encryption Library

- Client encrypt/decrypt data themselves before sending/ after receiving Amazon S3
- Customer fully manages key and encryption cycle

![[Attachments/Cloud/Amazon S3/Exported image 20260724102731-15.png|File Amazon S3 Encryption upload HTTPS File encryp...]]

### S3 CORS

Cross-Origin Resource Sharing
Browser mechanism that permits selected cross-origin requests.

- CORS does not grant S3 authorization; bucket, identity, and access-point
  policies still control whether a request is allowed.
- Configure allowed origins, methods, and headers narrowly.
- Origin = Scheme (protocol) + host (domain) + port (e.g. [https://www.example.com](https://www.example.com))

![[Attachments/Cloud/Amazon S3/Exported image 20260724102736-16.png|GET index.html Host httpmybuckethtml.s3website.usw...]]

### MFA Delete

MFA forces users to generate code on a device before doing important operations on S3

- Versioning must be enabled on the bucket
- Only the AWS account root user can enable or disable MFA Delete, and root
  credentials plus MFA are required for protected versioning changes or
  permanent version deletion.

### Access Logs

Server access logging provides detailed request records for operational and
security analysis.

- Delivery is best effort, so records can be delayed or omitted and should not
  be the sole source for a complete security audit.
- The destination bucket must be in the same AWS Region and use a supported
  configuration. Use CloudTrail S3 data events when auditable object-level API
  activity is required.

### Pre-Signed URLs

Generate Pre-signed URL using the S3 Console, AWS CLI, or SDK

- A presigned URL is a bearer capability limited by the creator's permissions,
  the request it signs, and the lifetime of the signing credentials.
- Configure a short expiration and protect the URL from unintended disclosure.

### S3 Locks

**Object Lock:** For active data in S3 buckets, prevent individual object versions from being deleted or overwritten

- Must have versioning enabled
- Protect object for fixed period, can be extended
- Governance Mode: Users with special permission can still delete object
- Compliance mode prevents deletion or shortening retention, including by the
  root user, for the specified retention period.
- A legal hold has no expiration and is independent of a retention period, but
  a principal with the required permission can remove it.

**Glacier Vault Lock:** For archived data in a Glacier vault, locks the vault policy itself

- Create and validate a vault-lock policy before locking it. A locked policy is
  immutable.

### S3 Access Points

Access points provide named endpoints with dedicated access policies for shared
datasets.

- Use separate access points to manage application- or team-specific access
  without relying on one large bucket policy.
- A general purpose bucket access point can be restricted to a VPC; clients
  then use an S3 VPC endpoint and all relevant policies must allow the request.
- Clients address an access point by its ARN, alias, or generated hostname,
  depending on the API and SDK.

## Availability Changes

- Amazon S3 Select is no longer available to new customers; existing customers
  can continue using it.
- Since November 7, 2025, S3 Object Lambda is available only to existing
  customers already using it and select AWS Partner Network partners. New
  designs should use a supported alternative such as Lambda behind CloudFront,
  API Gateway, or a function URL.

![[Attachments/Cloud/Amazon S3/Exported image 20260724102738-17.png|Policy x Grant RW to X Users finance prefix Financ...]]

**S3 Object Lambda**
Intercepts a standard GET request, runs a Lambda function to modify data before the app ever sees it

- Store one file, request upon Object Lambda Access Point will modify accordingly to the request user
- No need to save replicated transformed version of a file
- Uses standard AWS lambda
