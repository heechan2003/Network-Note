---
type: concept
domain: networking
status: imported
aliases:
  - HTTP
  - REST API
  - REST API (Representational State Transfer)
sources:
  - https://www.rfc-editor.org/rfc/rfc9110
  - https://www.rfc-editor.org/rfc/rfc9113
  - https://www.rfc-editor.org/rfc/rfc9114
  - https://www.rfc-editor.org/rfc/rfc6749
---

# Hypertext Transfer Protocol (HTTP) and REST APIs

HTTP is a family of stateless, application-level request/response protocols used
by the Web and many APIs.

- HTTP/1.1 and HTTP/2 normally run over TCP; HTTP/3 runs over QUIC/UDP
- Default ports are 80 for `http` and 443 for `https`
- Stateless means each request can be understood independently; applications
  can still maintain state in resources, databases, cookies, or tokens
- HTTP/1.1 uses a textual start line and fields, while HTTP/2 and HTTP/3 use
  binary framing
- Cookies: data stored on client to maintain state
- PLT (page load time): depends on content, protocols, bandwidth, RTT(Round trip time)
- HTTPS uses TLS. SSL is obsolete.
 
## Head-of-Line (HOL blocking)

Single delayed packet/request prevents rest of the queued packets/request from processing
 
Pipelining  
Allow client to send multiple http request back to back without waiting for response
 
|   |   |
|---|---|
|HTTP/1.0|Connections are non-persistent by default; keep-alive extensions existed|
|HTTP/1.1|Persistent connections by default; pipelining exists but saw limited deployment and retains application-layer HOL blocking|
|HTTP/2|Multiplexes streams and removes HTTP/1.1 response-order HOL blocking, but TCP loss can still block all streams|
|HTTP/3|Uses QUIC so loss affecting one stream does not normally block delivery on independent streams|
 
**HTTP/2 Multiplexing**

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

- A uniform interface and client/server separation allow implementations to
  evolve independently while preserving the agreed representation and
  protocol contract; incompatible API changes still require coordination

![[Attachments/Networking/HTTP and REST APIs/Exported image 20260724103852-1.png|Verb GET REST Server URI A URI A Variables REST Cl...]]  

### REST:Stateless

Each REST request contains the information needed to understand it without
requiring server-side client-session context from previous requests. This does
not prohibit durable resource state, authentication state represented by a
token, or caching.

- e.g. TCP: stateful, UDP: statless
 
### REST: Cacheable or Non-Cacheable

Responses identify whether and for how long they are cacheable. A REST system
does not require every response to be cached.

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
|4xx|client error|The request cannot be fulfilled as sent.<br><br>- 401 Unauthorized: Valid authentication credentials are required<br>- 403 Forbidden: The server understood the request but refuses to fulfill it<br>- 404 Not Found: The requested resource was not found or the server is unwilling to disclose it|
|5xx|server error|The server failed to fulfill an apparently valid request.<br><br>- 500 Internal Server Error: The server encountered an unexpected condition|
 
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

Uses a bearer token in an HTTP authorization field. Possession authorizes the
request according to the token's scope; a bearer token does not by itself prove
the presenter's identity.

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

- The client obtains a token through an authorization flow; the exact flow may
  authenticate a user, a client, both, or neither
- Client includes the token in the HTTP authorization header
- Attacker can steal token to gain access / token expires to mitigate this
 
### API Key Authentication

Uses a key issued by the API provider. An API key often identifies a calling
project or application and may not authenticate an end user.

![API call 
Authorization: X-API-Key abcd1234 
... 
.. 
€ 
Client app 
Resource server ](https://graph.microsoft.com/v1.0/users\('heechan2003092@gmail.com'\)/onenote/resources/0-aec61f60b446bc44bde5e4a4312035d4!1-248C0BA94E4FE209!sa3e6ce5d21024a4eaf3f26d41f2fef6b/$value)

- Client uses this key in each API call for authentication
- Lifetime and rotation behavior are provider defined
- Sent in
    - HTTP authorization header
    - URL query parameters are possible but discouraged because URLs are
      commonly logged and leaked through history or referrers
- Easier to implement than tokens
- Good for tracking API usage / often used by cloud services and third-party APIs
- Recommended to rotate regularly for security
 
### OAuth 2.0

OAuth 2.0 is an authorization framework for granting a client limited access to
protected resources.

- Security depends on the selected flow and deployment; current deployments
  should follow the OAuth security best-current-practice guidance and use TLS
- Examples
    - Sign-in experiences use OpenID Connect or another authentication layer on
      top of OAuth; OAuth alone is not a login protocol
    - Connecting apps to social media accounts
    - Calendar integration
- Used widely in web applications
 
**Operation**

1. Client app request authorization from resource owner to access resource
2. Resource owner grants authorization by logging into their account and giving permission
3. Client app exchanges the authorization grant for an access token from auth server
4. auth server provides access token to client app (like bearer authentication)
    1. Access-token lifetimes are policy dependent. An authorization server may
       optionally issue a refresh token so the client can request a new access
       token without repeating the user interaction.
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
