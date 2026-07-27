Microsoft's directory service, central phonebook, security guard and rulebook  
Centralized IAM for users and resources in an organization

## Physical Components

### ￼Domain Controller

A server (physical, virtual, cloud) that runs the AD domain services role, hosts AD database

- Respond to authentication
- Process logins
- Enforce policies
 
### AD Database

- Directory data
- log files

## Logical Components
 
### Domain

Logical group of objects that share AD database, security policies, and administrative boundaries

- Named using DNS (Domain Name System)
 
### Tree

Collection of one or more domains that share a contiguous namespace

- All domains in the tree trust each other, easier access resources across linked domains
 
### Forest

Root and largest boundary in an AD environment, collection of one or more domain trees that alls hare a common schema

- Ultimate security boundary
 ![Forests and Trees Domain Tree Forest Domain Tree D...](Exported%20image%2020260724102959-0.png)  

### Objects

|   |   |
|---|---|
|Users|The accounts used by people to log in|
|Computers|Accounts for client machines and servers on domain|
|Groups|Collection of users or other groups|
 
Orgaizational Units: Container object inside of domains grouping other objects

- Lowest level container can have group policies applied
- Organizations split up department into OUs (Sales, HR, IT..)