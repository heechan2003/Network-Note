---
type: concept
domain: cloud
status: imported
aliases:
  - S3
  - Simple Storage Service
---

# Amazon Simple Storage Service (S3)

Infinitely Scaling Storage

- S3 can host static websites and have them accessible on the internet
    - URL: [http://(bucket-name).s3-website-(aws-region).amazonaws.com](http://\(bucket-name\).s3-website-\(aws-region\).amazonaws.com)
 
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

Application can achieve at least 3500 PUT/COPY/POST/DELETE or 5500 GET/HEAD per second per prefix in a bucket

- No limits to number of prefixes in a bucket
 
**Multi-Part Upload:** Recommended for files \> 100MB, Must for 5GB, parallelize uploads

- faster and reliable upload

**S3 Transfer Acceleration:** Increase transfer speed by transferring file to an AWS cloudfront edge loaction which will forward the data to S3 bucket in target region  
**S3 Byte-Range Fetches:** Parellize GETs by requesting Specific byte ranges, better resilience in case of failures  
**S3 Select:** Retrieve only subsets of object data using SQL expressions
 
## Buckets

Containers for S3 objects with a globally unique name  
Store Objects (Files) in Buckets (Directories)

- Defined at regional level
 
### Naming

Shared Global Namespace: Globally unique name  
Account Regional Namespace: Allows for resue of the same bucket name across regions
 
**Constraints:** No Uppercase underscore, Not an IP, must start with lowercase letter or number, Must not start with prefix xn--, must not end with suffix -s3alias  
**DNS Routing:** Bucket Name = Hostname
 
### Versioning

Version files in Amazon S3

- Enabled at bucket level
- Same key overwrite will change the version
- Protect against unintended deletes, easy rollback to previous versions
- Existing files before versioning will have version null after versioning

![[Attachments/Cloud/Amazon S3/Exported image 20260724102703-0.png|User upload S3 Bucket mybucket Version 1 Version 2...]]  

### Replication (CRR & SRR)

Must enable versioning in source and destination buckets

- Cross Region Replication or Same Region Replication
- Buckets can be in different AWS accounts
- Copying is asynchronous

![[Attachments/Cloud/Amazon S3/Exported image 20260724102705-1.png|S3 Bucket euwest1 asynchronous replication S3 Buck...]]  

### Requester Pays

The requester instead of the bucket owner pays the cost of the request and the data download from the bucket

- Requester must be authenticated in AWS
- Helpful to share large datasets

![[Attachments/Cloud/Amazon S3/Exported image 20260724102709-2.png|Standard Bucket Owner Owner Requester Storage Cost...]]  

### Event Notification

Deliver event notifications to different services

- e.g. S3:ObjectCreated, S3:ObjectRemoved...
- can create as many S3 events as desired
- IAM permissions needed (Access Policy) to receive S3 event notification
- Lambda, SNS, SQS, EventBridge

![[Attachments/Cloud/Amazon S3/Exported image 20260724102711-3.png|events All events rules Over 18 AWS services as de...]]

**Amazon Event Bridge:** Archive, Replay Events, Reliable Delivery
 
## Objects

Object values are content of the body

- Objects (files) have a Key (FULL Path)
- Max Object size is 50TB
- Metadata (List of text key / value pairs - system or user metadata)
- Tags (Unicode Key / Value pair - up to 10) - useful for security / lifecycle
- Version ID (If versiong is enabled)
 
### Key

Composed of prefix + object name

![[Attachments/Cloud/Amazon S3/Exported image 20260724102712-4.png|s3mybucketmy_folderIanother_foldermy_file.txt]]  

### Batch Operations

Perform Bulk operations on exsiting S3 object with a single request

- A job consists of a list of objects, the action to perform and optional parameters

![[Attachments/Cloud/Amazon S3/Exported image 20260724102714-5.png|S3 Inventory Objects List Report Athena filter fil...]]

S3 Inventory: Scheduled reports of objects and metadata in a bucket  
Use S3 Inventory to get object list and use Athena to query and filter objects (ready for batch operation)
 
## Storage Lens

Understand Analyze and optimize storage across entire AWS organization

- Discover anomalies, identify cost efficiencies and apply data protection best practices
- Aggergate Data for organization, specific accounts, regions, buckets, or prefixes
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

Free Metric

- Automatically available to all
- Contains around 28 metrics
- Available for queries for 14 days

Advanced Metrics and Recommendations

- Advanced Metrics
- CloudWatch Publishing
- Prefix Aggergation
- Available for query for 15 months
 
## Storage Classes

**Standard**  
General purpose

- 99.99 availability
- Used for frequently accessed data
- Low latency and high throughput
- 2 concurrent facility failures
 
**Infrequent Access**  
For data less frequently accessed, requires rapid access when needed

- Standard: 99.9 availability, One Zone-Infrequent: 99.5 availability
- Disaster, Recovery Backups
 
**Glacier Storage**  
Low-cost object storage meant for archiving/backup

- Glacier instant retrieval: Millisecond retrieval minimum storage 90 days
- Glacier Flexible/Expedited Retrieval: standard and bulk options minimum storage 90 days
    - Provisioned capacity: Ensure retrieval capacity for expedited retrievals
- Glacier Deep Archive: Standard and Bulk minimum storage 180 days
 
**Intelligent Tiering**  
Moves objects automatically between Access Tiers based on Usage

- Small monthly monitoring and auto-tiering fee
- No retrieval charges
 
**Express One Zone**  
High performance, single availability Zone storage class

- Objects stored in a directory bucket (Bucket in a single AZ)
- handle 100000s requests per second with single-digit latency, 10x better performance than standard
- Co-locate storage and compute resources in same AZ
 
### Lifecycle Rules

![[Attachments/Cloud/Amazon S3/Exported image 20260724102717-7.png|Standard Standard IA Intelligent Tiering OneZone I...]]

**Transaction Actions:** Configure object to transititon to another storage class  
**Expiration Action:** Configure object to expire after some time
 
**S3 Analytics:** Helps decide to transition object to right storage class

- Recommendations for Standard and Standard IA
- Report update daily
 
## Security

User-Based

- IAM Policies - Which API calls should be alllowed for a specific user from IAM
 
Resource-Based

- Bucket Policies: Bucket wide rules from the S3 console - allows cross account
- Object Access Control List (ACL) - Finer grain, can be disabled
- Bucket Access Control List (ACL) - Less common, can be disabled
 
### S3 Bucket Policies

- Grant public access to bucket
- Force Object to be encrypted at upload
- Grant access to another account (Cross Account)
- Force Encryption in Transit(aws:SecureTransport) SSL/TLS
- Evaluated before encryption (can be used to overwrite default encryption)
 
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
- Enabled default for new buckets & objects
- Header:" x-amz-server-side-encryption: "AES256"

![[Attachments/Cloud/Amazon S3/Exported image 20260724102726-12.png|Amazon S3 Object upload HTTPS Header Encryption Us...]]  

**SSE-KMS (Server Side Encryption Key Management Service)**  
Encryption USing keys handled and managed by AWS KMS

- KMS advantages: user control + audit key usage using CloudTrail
- Object is encrypted server side
- Imacted by KMS Limit
- Header:" x-amz-server-side-encryption: "aws:kms"

![[Attachments/Cloud/Amazon S3/Exported image 20260724102728-13.png|Amazon S3 Object upload HTTPS Header Encryption Us...]]  

**SSE-C (Server Side Encryption Customer Provided Key)**  
Encryption using keys fully managed by customers outside of AWS

- Amazon S3 doess not store encryption keys provided
- HTTPS must be used

![[Attachments/Cloud/Amazon S3/Exported image 20260724102730-14.png|Amazon S3 Object 8 upload HTTPS ONLY Encryption Us...]]  

**Client-Side Encryption**  
Use Client libraries such as Amazon S3 Client-Side Encryption Library

- Client encrypt/decrypt data themselves before sending/ after receiving Amazon S3
- Customer fully manages key and encryption cycle

![[Attachments/Cloud/Amazon S3/Exported image 20260724102731-15.png|File Amazon S3 Encryption upload HTTPS File encryp...]]  

### S3 CORS

Cross-Origin Resource Sharing  
Web Browser based machanism to allows requests to other origins while visiting the main origin

- Security Risk: Same-Origin policy, no new
- CORS can be configured on a S3 bucket so its allowed to share its files with a website living on a different domain/bucket
- Origin = Scheme (protocol) + host (domain) + port (e.g. [https://www.example.com](https://www.example.com))

![[Attachments/Cloud/Amazon S3/Exported image 20260724102736-16.png|GET index.html Host httpmybuckethtml.s3website.usw...]]  

### MFA Delete

MFA forces users to generate code on a device before doing important operations on S3

- Versioning must be enabled on the bucket
- Only bucket owner can enable/disable MFA delete
 
### Access Logs

Audit purpose, log all access to S3 buckets

- Any request made to S3, from any account, will be logged to another bucket
- Data used to analyze
- Target bucket must be in same AWS region
 
### Pre-Signed URLs

Generate Pre-signed URL using the S3 Console, AWS CLI, or SDK

- Users given a pre-signed URL inherit the permission of the user that generated the URL
- Can be expired
 
### S3 Locks

**Object Lock:** For active data in S3 buckets, prevent individual object versions from being deleted or overwritten

- Must have versioning enabled
- Protect object for fixed period, can be extended
- Governance Mode: Users with special permission can still delete object
- Compliance Mode: No one can delete the object including root user
- Legal Hold: Indefinite lock with no expiration date / separated from retention period
 
**Glacier Vault Lock:** For archived data in a Glacier vault, locks the vault policy itself

- Creat policy and lock, can't be changed or deleted once locked
 
### S3 Access Points

Unique hostanmes (endpoints) with own dedicated access policies

- allows to manage permissions for different teams without making single large bucket policy
- Give each team an endpoint, manage policy specific to that endpoint (Each AP, one policy)
- VPC Restriction: Create Access point that only works inside a specific VPC
    - A VPC Endpoint, Policy created within VPC \> connected to VPC origin access point \> S3 Bucket
- DNS Name: Instead of accessing bucket name, access AP's unique ARN/alias
- Thousands of APs per bucket

![[Attachments/Cloud/Amazon S3/Exported image 20260724102738-17.png|Policy x Grant RW to X Users finance prefix Financ...]]  

**S3 Object Lambda**  
Intercepts a standard GET request, runs a Lambda function to modify data before the app ever sees it

- Store one file, request upon Object Lambda Access Point will modify accordingly to the request user
- No need to save replicated transformed version of a file
- Uses standard AWS lambda