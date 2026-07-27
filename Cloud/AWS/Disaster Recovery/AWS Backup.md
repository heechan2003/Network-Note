---
type: concept
domain: cloud
status: imported
---

# AWS Backup

Centralized Backup Mangement Service

- Centrally automate and manage backups across AWS services
- Tag-based Backups: AWS backup automatically protects matching resources
- Cross-Region Backup: AWS backup can copy backups to another region
- Cross-Account Backup: Protection against accidental deletion

![[Attachments/Cloud/AWS Backup/Exported image 20260724102401-0.png|Assign AWS Resources K 7 EC2 EBS S3 N Create Backu...]]  

## Backup Plan

Contains

- Backup frequency
- Backup Window
- Retention period
- Cold storage Transition
 
## PITR (Point-In-Time Recovery)

Allows recovery to a specific moment

- DynamoDB, RDS, Aurora
 
## AWS Backup Vault

where Backups are stored in

![[Attachments/Cloud/AWS Backup/Exported image 20260724102403-1.png|C backup Backup Vault Lock Policy Backups cant be ...]]  

**AWS Backup Vault Lock**  
Creates WORM(Write Once Read Many) model

- Protect backups from Ransomware, Accidental deletion, Malicious admins