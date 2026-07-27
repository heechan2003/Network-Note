# Auto Scaling Group

![Auto Scaling Group EC2 EC2 EC2 EC2 EC2 EC2 EC2 Ins...](Exported%20image%2020260724101952-0.png)  

### Goals

- Scale out: Add EC2 instances
- Scale in: Remove EC2 instances
    - Maintain balance between AZs
    - If AWS must choose between instances, terminate instances with older launch template
- Minimum and Maximum running EC2 instances
- Automatically register new instances to load balancer
- Re-create an EC2 instance in case a previous one is terminated

![Users Elastic Load Balancer ELB can check the heal...](Exported%20image%2020260724101953-1.png)  

### Launch Template

![ASG Launch Template AMI Instance EBS Volumes Type ...](Exported%20image%2020260724101958-2.png)

+ Min Size / Max Size / Initial Capacity / Scaling policies
   

### Auto Scaling

ASG scaling based on CloudWatch alarms

- Alarm monitors a metric, scale based on alarm

![O Auto Scaling Group trigger Scaling EC2 EC2 EC2 E...](Exported%20image%2020260724102001-3.png)  

### Scaling Cooldown

After scaling activity happens, cooldown period (default 300 seconds)

- ASG does not launch or terminate other instances during cooldown

![Scaling Action Occurs Launch or No Default Teminat...](Exported%20image%2020260724102002-4.png)  

## Scaling Policies

### Dynamic Scaling

- Target Tracking Scaling: on specific metric e.g. (Average ASG CPU around 40%)
- Simple / Step Scaling: On one or many scaling adjustments e.g. (When a cloudwatch alarm is triggered (CPU \> 70%) then add 2 units - Cooldown period, slightly worse performance than target tracking
 
### Scheduled Scaling

Anticipate scaling based on known usage pattern
 
### Predictive Scaling

Use Machine Learning to forecast demand
 
### Metrics

CPUUtilization: Average CPU utilization across instances  
RequestCountPerTarget: Make sure number of EC2 instance is stable  
Average Network in/out  
Any custom metric