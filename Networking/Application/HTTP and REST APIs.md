---
type: concept
domain: networking
status: imported
aliases:
  - HTTP
  - REST API
  - REST API (Representational State Transfer)
---

# Hypertext Transfer Protocol (HTTP) and REST APIs

Hypertext transfer protocol, foundation of data communication for the world wide web

- TCP (port 80)
- Stateless; server does not remember past requests
- HTTP requests
    - ASCII text-based messages
    - Request-line, Headers, Blank line, Body structured
- Cookies: data stored on client to maintain state
- PLT (page load time): depends on content, protocols, bandwidth, RTT(Round trip time)
- HTTPS uses SSL/TLS (Secure Socket Layer/Transport Layer Security)
 
## Head-of-Line (HOL blocking)

Single delayed packet/request prevents rest of the queued packets/request from processing
 
Pipelining  
Allow client to send multiple http request back to back without waiting for response
 
|   |   |
|---|---|
|HTTP/1.0|Non-persistent connections; huge overhead|
|HTTP/1.1|Persistent connections + pipelining; better efficiency but HOL blocking|
|HTTP/2|Multiplexing; solves HOL blocking at the HTTP level|
|HTTP/3|QUIC (UDP) removes TCP's head-of-line blocking|
 
**HTTP/2 (Pipelining)**

![[Attachments/Networking/HTTP and REST APIs/Exported image 20260724103851-0.png|Screenshot 20250818 at 3.35.18 PM.png]]  

## REST API (Representational State Transfer)

Describes set of rules about how the API should work

- Typically uses HTTP(S)
 
## REST API Constraints

Six constraints in total  
**REST:Layered-System**  
**REST:Uniform Interface**  
**REST:Code on Demand (Optional)**
 
### REST:Client-Server

Client uses API calls to access the resources on the server

- Interfae between client and server must not break when client or server application changes
- change and evolve independently

![[Attachments/Networking/HTTP and REST APIs/Exported image 20260724103852-1.png|Verb GET REST Server URI A URI A Variables REST Cl...]]  

### REST:Stateless

REST APIs exchanges are stateless, seperate event independent of all past exchanges between client and server, server does not store informations about previous request from the cloient to determine next response

- e.g. TCP: stateful, UDP: statless
 
### REST: Cacheable or Non-Cacheable

Must support caching of data

- Caching: storing data for future use
 
## CRUD (Create Read Update Delete)

![[Attachments/Networking/HTTP and REST APIs/Exported image 20260724103854-2.png|Purpose CRUD Operation HTTP Verb Create new variab...]]  

### HTTP Request

![[Attachments/Networking/HTTP and REST APIs/Exported image 20260724103856-3.png|Verb GET HTTP Server URI A HTTP Client URI A Varia...]] ![[Attachments/Networking/HTTP and REST APIs/Exported image 20260724103858-4.png|POST apiv1aclrules HTTP2 Start Line Three pieces o...]]

**HTTP Header**

![[Attachments/Networking/HTTP and REST APIs/Exported image 20260724104000-5.png|IP TCP Header Header Verb URI Additional Headers D...]]

HTTP Verb: POST, GET, PUT, PATCH, DELETE  
URI (Uniform Resource Identifier): indicates resource its trying to access

![https://sandboxdnac.cisco.com/dna/intent/api/v1/network-device 
scheme 
authority 
path ](https://graph.microsoft.com/v1.0/users\('heechan2003092@gmail.com'\)/onenote/resources/0-88b6ae43ad9c484a9450a2fbfb308b5c!1-248C0BA94E4FE209!sa3e6ce5d21024a4eaf3f26d41f2fef6b/$value)  

### HTTP Response

**Status Code**  
Indicates request status as well as other details

|   |   |   |
|---|---|---|
|1xx|Informational|request received, continuing process<br><br>- 102 Processing: received request, response not yet available|
|2xx|successful|request successfully received, understood and accepted<br><br>- 200 OK: request succeeded<br>- 201 Created: request succeeded, resource created|
|3xx|redirection|further action needs to be taken in order to complete request<br><br>- 301 Moved Permanently: Request resource has been moved, server indicates its new location|
|4xx|client error|request contains bad syntax or can't be fulfiled<br><br>- 403 Unauthorized: Client must authenticate to get response<br>- 404 Not Found: Requested resource was not found|
|5xx|server error|Server failed to fulfill an apparently valid request<br><br>- 500 Internal Serval Error: Server encountered something unexpected / doesn't know how to handle|
 
## REST API Authentication

![Who are 
. . 
you? 
API call 
API 
Data ](https://graph.microsoft.com/v1.0/users\('heechan2003092@gmail.com'\)/onenote/resources/0-00d25e2f364e1a408f3c61002e0c6fdd!1-248C0BA94E4FE209!sa3e6ce5d21024a4eaf3f26d41f2fef6b/$value)  

### Basic Authentication

Sends username/password in every request encoded in Base64

- Authorization field in HTTP Headers
- Base64: encoding scheme, not encryption / a way of representing data, easily decoded
- Simple and easy to implement / Attackers can steal if connection not properly secured
 
### Bearer Authentication

Uses a token (bearer token) as an HTTP header in each request to verify the client's identity

![1) Request token 
2) Grant token 
.. 
€ 
Auth server 
Client app 
3) API call with token 
... 
4) Response 
€ 
Resource server ](https://graph.microsoft.com/v1.0/users\('heechan2003092@gmail.com'\)/onenote/resources/0-325f97ace86ff944bac5c74cf3f15288!1-248C0BA94E4FE209!sa3e6ce5d21024a4eaf3f26d41f2fef6b/$value)

- Client first obtains a token by authenticating with an authorization server
- Client includes the token in the HTTP authorization header
- Attacker can steal token to gain access / token expires to mitigate this
 
### API Key Authentication

Uses Static key issued by the API provider

![API call 
Authorization: X-API-Key abcd1234 
... 
.. 
€ 
Client app 
Resource server ](https://graph.microsoft.com/v1.0/users\('heechan2003092@gmail.com'\)/onenote/resources/0-aec61f60b446bc44bde5e4a4312035d4!1-248C0BA94E4FE209!sa3e6ce5d21024a4eaf3f26d41f2fef6b/$value)

- Client uses this key in each API call for authentication
- Static, remains valid until revoked
- Sent in
    - HTTP authorization header
    - URL (e.g. add ?api_key=abcd1234 to the end of the url) / not recommended
    - a cookie
- Easier to implement than tokens
- Good for tracking API usage / often used by cloud services and third-party APIs
- Recommended to rotate regularly for security
 
### OAuth 2.0

Provides access delegation, granting third-party applications limited access to resources on behalf of the resource's owner

- Secure framework that grants access via access tokens
- Examples
    - Logging with Google
    - Connecting apps to social media accounts
    - Calendar integration
- Used widely in web applications
 
**Operation**

1. Client app request authorization from resource owner to access resource
2. Resource owner grants authorization by logging into their account and giving permission
3. Client app exchanges the authorization grant for an access token from auth server
4. auth server provides access token to client app (like bearer authentication)
    1. Tokens expire after short period, OAuth2.0 provides refresh tokens without requiring user to login everytime
5. client app sends access token to server
6. server validates the token and provides the requested resource

![1) Authorization Request 
The account owner granting 
2) Authorization grant 
access to their data (e.g., 
Resource owner 
logging in via Google). 
... 
The app requesting access 
3) Authorization grant 
(e.g., a scheduling app). 
Issues access tokens after 
Client app 
4) Access token 
user approval (e.g., Google's 
Auth server 
OAuth service). 
5) Access token 
Hosts the protected resource 
6) Protected resource 
(e.g., Google Calendar data). 
Resource server ](https://graph.microsoft.com/v1.0/users\('heechan2003092@gmail.com'\)/onenote/resources/0-83489b891e1f354daee8cfeb9ca045c1!1-248C0BA94E4FE209!sa3e6ce5d21024a4eaf3f26d41f2fef6b/$value)
