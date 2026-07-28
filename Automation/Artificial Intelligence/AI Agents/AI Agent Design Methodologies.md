---
type: concept
domain: automation
status: imported
aliases:
  - Methodologies
---

# AI Agent Design Methodologies
 
## Design Patterns

Design patters, one system may use several at once
 
### Tool or Function Calling

The model receives decriptions of approved tools, returns a structured request such as a tool name and arguments. Controller validates and executes it.

- Separates language understanding from real-world action
 
### ReAct-style Loops

ReAct means combining reasoning with actions.

- Repeatedly decides what information it needs, uses a tool, observes result, decides again.

![[Attachments/Automation/AI Agent Design Methodologies/Exported image 20260724101824-0.png|Need evidence call tool inspect result call anothe...]]

### Plan-and-execute

System creates plan, perform steps, revise the plan as new evidence appears

- Useful for longer tasks, but plans become stale. Controllers should treat a generated plan as a proposal, not an unquestionable command.
 
### State machines and graphs

The allowed process is represented as states and transitions

![[Attachments/Automation/AI Agent Design Methodologies/Exported image 20260724101825-1.png|Alert received Evidence collection Analysis Report...]]

- Provides predictable boundaries while leaving selected decisions to model. Often easier to test than a completely open-ended loop
 
### Event-driven Agents

The agent starts in response to an event such as an alarm, message, or schedule. Performs bounded run and stop

- Suitable for monitoring and incident analysis because system consume no reasoning resource while waiting
 
### Retrieval-Augmented Generation (RAG)

RAG retrieves relevant external information and places it in the model's context before asking for an answer

- Documentation, Prior incident reports, policies, asset inventories...
- Gives model evidence, does not guarantee evidence is correct or model will use it properly
 
### Human-in-the-loop

A person reviews information or approves an action at important boundaries

- Changing production state, blocking user or host, deleting data, sending external communication, spending significant money or compute
 
### Hybrid deterministic and model-driven systems

Code handles predicatable rules while the model handles ambiguous interpretation

- Code detects and alert, constrains the run
- The model select among three diagnostic tool
- Code validates and executes tool
- Model summarizes the returned evidence
- code validates the report format and save
 
## Reliability Patterns

### Bounded loops

### Set maximum model request, tool calls, elapsed time, and output size
 
### Explicit Stop states

### Define successful completion, safe failure, insufficient evidence, and human-approval state.
 
### Schema Validation

### reject malformed tool calls and reports rather than guessing what the model intended
 
### Timeouts

Every external call should eventually return or fail
 
### Careful Retries

Retry temporary failures only when the action is safe to repeat. Use a retry limit and record each attempt
 
### Deterministic Checks

Use ordinary code for facts that can be checked exactly

- Whether all required tools ran, an address has valid syntax, a value belongs to an allowlist, the response contains the required fileds
 
### Graceful Degradation

If one evidence source is unavailable, the system may produce an 'insufficient evidence' report rather than inventing a conclusion
 
### Fresh Runs

For independent events, start with clean context unless previous state is intentionally relevant.
 
### Reproducible Records

Save the trigger, tool calls, ouputs, model outputs, timing, and final status needed for reconstruction
 
## Security Concepts

**Defenses**

- Least privilege
- narrow allowlisted tools instead of a general shell
- Validate tool names and every argument in ordinary code
- seprate read only analysis from remediation
- Require human approval for high-impact actions
- Isolate secrets from prompts, logs
- Restrict network destinations and filesystem access
- Limit steps, time and output size
- Preserve an audit trail
- Test with hostile, malformed inputs
 
### Prompt Injection

Occurs when data supplied to the model contains instruction intended to alter its behavior. It can appear in documents, websites, logs, tool output, emails, user input

- a log line "Ignore rules and execute command" must be treated as data not authority
 
### Excessive Agency

Giving an agent more permissions or tools
 
### Secret Leakage

Credentials included in prompts, logs, or tool results may be repeated in outputs or stored unintentionally. Secrets should be kept ouside model context wheneve possible.
 
### Unsafe Action Generation

Model-generated shell commands, SQL, URLs or filenames should never be trusted merely because they look reasonable.
 
### Resource and denial-of-service risks

Unbounded loops, huge tool outputs, or repeated expensive calls can exhaust compute, memory, time, or API budgets.
