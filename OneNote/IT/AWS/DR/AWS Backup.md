## AWS Backup

Centralized Backup Mangement Service

- Centrally automate and manage backups across AWS services
- Tag-based Backups: AWS backup automatically protects matching resources
- Cross-Region Backup: AWS backup can copy backups to another region
- Cross-Account Backup: Protection against accidental deletion

![Assign AWS Resources K 7 EC2 EBS S3 N Create Backu...](Exported%20image%2020260724102401-0.png)  

### Backup Plan

Contains

- Backup frequency
- Backup Window
- Retention period
- Cold storage Transition
 
### PITR (Point-In-Time Recovery)

Allows recovery to a specific moment

- DynamoDB, RDS, Aurora
 
### AWS Backup Vault

where Backups are stored in

![C backup Backup Vault Lock Policy Backups cant be ...](Exported%20image%2020260724102403-1.png)  

**AWS Backup Vault Lock**  
Creates WORM(Write Once Read Many) model

- Protect backups from Ransomware, Accidental deletion, Malicious admins