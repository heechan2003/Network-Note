# Invisible Internet Project

Anonymizing message oriented P2P network

- All nodes are routers (No exit, entry router) / Fully decentralized, P2P (no DS)
- UDP based
- Has warm up period to learn about peers
 
## Operation

### Garlic routing

### Bundles multiple encrypted messages together and sends them through temporary unidirectional tunnels

- Outbound traffic takes a completely different path than inbound reply

![NetworkDbDHT Alice 1 2 Os Bob 3 4 Dave 5 6 Charlie...](Exported%20image%2020260724140944-0.png)  

### NetDB

### Network database based on DHT hosted at Floodfill routers (about 20000)

**DHT (Distibuted Hash Table):** Every node is also a router that stores small portion of the network map
 
### I2P Tunnels

Application in I2P reachable through location independent identifier not IP

![12P Tunnels Outbound Tunnel Inbound Tunnel Gateway...](Exported%20image%2020260724140945-1.png)