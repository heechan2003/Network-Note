---
type: concept
domain: networking
status: reviewed
aliases:
  - HTTP
  - Hypertext Transfer Protocol
sources:
  - https://www.rfc-editor.org/rfc/rfc9110
  - https://www.rfc-editor.org/rfc/rfc9113
  - https://www.rfc-editor.org/rfc/rfc9114
  - https://www.rfc-editor.org/rfc/rfc6838
  - https://www.rfc-editor.org/rfc/rfc5789
---

# Hypertext Transfer Protocol (HTTP)
HTTP is a family of stateless, application-level request/response protocols used by the Web and many APIs
- HTTP/1.1 and HTTP/2 normally run over TCP; HTTP/3 runs over QUIC/UDP
- HTTP default port: 80 / HTTPS default port: 443
- Stateless means each request can be understood independently; applications can still maintain state in resources, databases, cookies, or tokens
- Cookies: data stored on client to maintain state
- PLT (page load time): depends on content, protocols, bandwidth, RTT(Round trip time)
- HTTPS uses TLS / SSL is obsolete
 
## Head-of-Line (HOL blocking)
Single delayed packet/request prevents rest of the queued packets/request from processing
 
**Pipelining** 
Allow client to send multiple http request back to back without waiting for response

|HTTP Version|Connection and Multiplexing Behavior|
|---|---|
|HTTP/1.0|Connections are non-persistent by default; keep-alive extensions existed|
|HTTP/1.1|Persistent connections by default; pipelining exists but saw limited deployment and retains application-layer HOL blocking|
|HTTP/2|Multiplexes streams and removes HTTP/1.1 response-order HOL blocking, but TCP loss can still block all streams|
|HTTP/3|Uses QUIC so loss affecting one stream does not normally block delivery on independent streams|
 
**HTTP/2 Multiplexing**
![[Attachments/Networking/Hypertext Transfer Protocol (HTTP)/Exported image 20260724103851-0.png|Screenshot 20250818 at 3.35.18 PM.png]] 
## HTTP Message
Only start line differs between a request and a response
- HTTP/2 and HTTP/3 carry the same fields in binary frames, with pseudo-headers such as `:method`, `:path`, and `:status` in place of the textual start line

### Headers
`Name: value` metadata fields carried in both requests and responses

| Header          | Sent In              | Purpose                                              |
| --------------- | -------------------- | ---------------------------------------------------- |
| `Content-Type`  | Request and response | Media type of the body being sent                    |
| `Accept`        | Request              | Media types the client wants back                    |
| `Authorization` | Request              | Client credentials                                   |
| `Location`      | Response             | URI of a newly created resource or a redirect target |

**Media Types**
Standard label for the format of a message body / also called MIME type
```text
type/subtype[+suffix][; parameters]
```

|Media Type|Meaning|
|---|---|
|`text/html`|Web page|
|`image/png`|PNG image|
|`application/json`|Generic JSON|
|`application/json; charset=utf-8`|JSON with a character-encoding parameter|

### HTTP Request
![[Attachments/Networking/Hypertext Transfer Protocol (HTTP)/Exported image 20260724103856-3.png|Verb GET HTTP Server URI A HTTP Client URI A Varia...]]![[Attachments/Networking/Hypertext Transfer Protocol (HTTP)/Exported image 20260724103858-4.png|POST apiv1aclrules HTTP2 Start Line Three pieces o...]]

**HTTP Methods**

|Method|Purpose|Safe|Idempotent|
|---|---|---|---|
|GET|Retrieve the target resource|Yes|Yes|
|HEAD|Retrieve only the headers a GET would return|Yes|Yes|
|POST|Submit data for the target resource to process, often creating a new resource|No|No|
|PUT|Create or replace the target resource with the request body|No|Yes|
|PATCH|Apply a partial modification to the target resource|No|No|
|DELETE|Remove the target resource|No|Yes|
|OPTIONS|Describe the communication options for the target resource|Yes|Yes|
- Safe: does not change server state
- Idempotent: sending the same request repeatedly has the same effect as sending it once
	- idempotent requests can be retried after a failure (e.g. PUT but not POST)

**URI (Uniform Resource Identifier)**
Indicates resource its trying to access
- URL (Uniform Resource Locator): type of URI that also specifies how to locate that resource

### HTTP Response
Status Codes Indicates request status as well as other details
![[Hypertext Transfer Protocol (HTTP)-img-20260929-220558.png]]

**1xx Informational**
Request received, continuing process
- 102 Processing: received request, response not yet available

**2xx Successful**
Request successfully received, understood, and accepted
- 200 OK: request succeeded
- 201 Created: request succeeded, resource created
- 204 No Content: request succeeded, no content in the response body

**3xx Redirection**
Further action needs to be taken in order to complete the request
- 301 Moved Permanently: requested resource has been moved, server indicates its new location

**4xx Client Error**
The request cannot be fulfilled as sent
- 400 Bad Request: the server cannot process the request because of a client error such as malformed syntax
- 401 Unauthorized: valid authentication credentials are required
- 403 Forbidden: the server understood the request but refuses to fulfill it
- 404 Not Found: the requested resource was not found or the server is unwilling to disclose it
- 406 Not Acceptable: the server cannot produce a response in any format listed in the Accept header
- 409 Conflict: the request conflicts with the current state of the target resource
- 415 Unsupported Media Type: the server does not support the media type of the request body
- 429 Too Many Requests: the client sent too many requests in a given period (rate limiting) / the response may include a `Retry-After` header telling the client how long to wait

**5xx Server Error**
The server failed to fulfill an apparently valid request
- 500 Internal Server Error: the server encountered an unexpected condition
