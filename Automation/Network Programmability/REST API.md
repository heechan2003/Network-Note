---
type: concept
domain: automation
status: draft
aliases:
  - REST
  - REST API (Representational State Transfer)
  - Representational State Transfer
sources:
  - https://www.rfc-editor.org/rfc/rfc6749
---

# REST API
Representational State Transfer (REST) is an architectural style that describes a set of rules about how an API should work
- Typically runs over HTTP or HTTPS

## REST API Constraints
### Client-Server
Client uses API calls to access the resources on the server
- Uniform interface and client/server separation allow implementations to evolve independently while preserving the agreed representation and protocol contract
- incompatible API changes still require coordination
![[Attachments/Automation/REST API/Exported image 20260724103852-1.png|Verb GET REST Server URI A URI A Variables REST Cl...]]

### Stateless
Each REST request contains the information needed to understand it without requiring server-side client-session context from previous requests
- Does not prohibit durable resource state, authentication state represented by a token, or caching

### Cacheable
Responses identify whether and for how long they are cacheable (Version number)
- REST system does not require every response to be cached
- Caching: storing data for future use

### Layered System
REST allows layered system / Deploy API on one server and data on another server
- Extra layer should not affect communications between client and server

### Uniform Interface
Interface is decoupled from implementation
- Identification of resources: Each resource must be uniquely identifiable via a URI
- Manipulation of resources through representations: Client can't interact directly with a server's resource (e.g. SQL query directly from server's database)
	1. Request representation of the resource
	2. Update representation with new data
	3. Send representation of the resource to the server
- Self-descriptive message: Each message must include enough information so the receiver can understand it
- Hypermedia asa the engine of application state(HATEOAS): Response from the API should include links to other parts of the API (similar to website browsing)

### Code on Demand
Server can optionally include executable code to a client (e.g. Java applet or JS)
- Server usually sends static representation (JSON, XML) instead
- Optional constraint

## CRUD (Create Read Update Delete)
![[Attachments/Automation/REST API/Exported image 20260724103854-2.png|Purpose CRUD Operation HTTP Verb Create new variab...]]
Status codes: [[Networking/Application/Hypertext Transfer Protocol (HTTP)#HTTP Response|HTTP status codes]]

## REST API Authentication
### Basic Authentication
Sends username/password in every request encoded in Base64
- Authorization field in HTTP Headers
- Base64: encoding scheme, not encryption / a way of representing data, easily decoded
- Simple and easy to implement / Attackers can steal if connection not properly secured

### Bearer Authentication
Uses a bearer token in an HTTP authorization field / Possession authorizes the request according to the token's scope
- bearer token does not by itself prove the presenter's identity.
- The client obtains a token through an authorization flow; the exact flow may authenticate a user, a client, both, or neither
- Client includes the token in the HTTP authorization header
- Attacker can steal token to gain access / token expires to mitigate this

### API Key Authentication
Uses a key issued by the API provider / API key often identifies a calling project or application and may not authenticate an end user
- Client uses this key in each API call for authentication
- Lifetime and rotation behavior are provider defined
- Sent in
    - HTTP authorization header
    - URL query parameters are possible but discouraged because URLs are commonly logged and leaked through history or referrers
- Easier to implement than tokens
- Good for tracking API usage / often used by cloud services and third-party APIs
- Recommended to rotate regularly for security

### OAuth 2.0
OAuth 2.0 is an authorization framework for granting a client limited access to protected resources
- Security depends on the selected flow and deployment; current deployments should follow the OAuth security best-current-practice guidance and use TLS
- Examples
    - Sign-in experiences use OpenID Connect or another authentication layer on top of OAuth; OAuth alone is not a login protocol
    - Connecting apps to social media accounts
    - Calendar integration
- Used widely in web applications

**Operation**
1. Client app request authorization from resource owner to access resource
2. Resource owner grants authorization by logging into their account and giving permission
3. Client app exchanges the authorization grant for an access token from auth server
4. auth server provides access token to client app (like bearer authentication)
    - Access-token lifetimes are policy dependent
    - Authorization server may optionally issue a refresh token so the client can request a new access token without repeating the user interaction
5. client app sends access token to server
6. server validates the token and provides the requested resource
