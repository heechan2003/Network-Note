# Amazon MQ

Managed message broker service that allows you to lift and shift existing applications on premise directly into AWS without rewriting any code
 
## Engines

### Apache ActiveMQ

Runs primary broker instance in one AZ and standby broker instance in second AZ

- Data replicated across both
- Active instance fails then Amazon MQ automatically fails over standby instance

![Region M useast1 ACTIVE Availability Zone useast1a...](Exported%20image%2020260724102139-0.png)  

### RabbitMQ

Connects multiple broker instances across multiple AZs into a single logical cluster behind a single network endpoint for redundancy and high throughput