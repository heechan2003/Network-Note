---
type: concept
domain: automation
status: imported
aliases:
  - Methodologies
sources:
  - https://csrc.nist.gov/pubs/ai/100/2/e2025/final
  - https://www.nist.gov/blogs/caisi-research-blog/insights-ai-agent-security-large-scale-red-teaming-competition
---

# AI Agent Design Methodologies
 
## Design Patterns

A system may combine several design patterns.
 
### Tool or Function Calling

The model receives descriptions of approved tools and returns a structured request such as a tool name and arguments. The controller validates and executes it.

- Separates language understanding from real-world action
 
### ReAct-style Loops

ReAct means combining reasoning with actions.

- Repeatedly decides what information it needs, uses a tool, observes the result, and decides again.

![[Attachments/Automation/AI Agent Design Methodologies/Exported image 20260724101824-0.png|Need evidence call tool inspect result call another...]]

### Plan-and-execute

The system creates a plan, performs steps, and revises the plan as new evidence appears.

- Useful for longer tasks, but plans become stale. Controllers should treat a generated plan as a proposal, not an unquestionable command.
 
### State machines and graphs

The allowed process is represented as states and transitions.

![[Attachments/Automation/AI Agent Design Methodologies/Exported image 20260724101825-1.png|Alert received Evidence collection Analysis Report...]]

- Provides predictable boundaries while leaving selected decisions to the model. It is often easier to test than a completely open-ended loop.
 
### Event-driven Agents

The agent starts in response to an event such as an alarm, message, or schedule, performs a bounded run, and then stops.

- Suitable for monitoring and incident analysis because the system need not make model calls while waiting for an event.
 
### Retrieval-Augmented Generation (RAG)

RAG retrieves relevant external information and places it in the model's context before asking for an answer

- Documentation, prior incident reports, policies, and asset inventories
- Gives the model evidence, but does not guarantee that the evidence is correct or that the model will use it properly
 
### Human-in-the-loop

A person reviews information or approves an action at important boundaries

- Changing production state, blocking user or host, deleting data, sending external communication, spending significant money or compute
 
### Hybrid deterministic and model-driven systems

Code handles predictable rules while the model handles ambiguous interpretation.

- Code detects an alert and constrains the run.
- The model selects among three diagnostic tools.
- Code validates and executes the requested tool.
- Model summarizes the returned evidence
- Code validates and saves the report.
 
## Reliability Patterns

### Bounded loops

Set maximum numbers of model requests and tool calls, together with elapsed-time and output-size limits.
 
### Explicit Stop states

Define states for successful completion, safe failure, insufficient evidence, and human approval.
 
### Schema Validation

Reject malformed tool calls and reports rather than guessing what the model intended.
 
### Timeouts

Every external call should eventually return or fail
 
### Careful Retries

Retry temporary failures only when the action is safe to repeat. Use a retry limit and record each attempt
 
### Deterministic Checks

Use ordinary code for facts that can be checked exactly

- Whether all required tools ran, an address has valid syntax, a value belongs to an allowlist, or the response contains the required fields
 
### Graceful Degradation

If one evidence source is unavailable, the system may produce an 'insufficient evidence' report rather than inventing a conclusion
 
### Fresh Runs

For independent events, start with clean context unless previous state is intentionally relevant.
 
### Reproducible Records

Save the trigger, tool calls, tool outputs, model outputs, timing, and final status needed for reconstruction.
 
## Security Concepts

**Defenses**

- Least privilege
- Narrow, allowlisted tools instead of a general shell
- Validate tool names and every argument in ordinary code
- Separate read-only analysis from remediation
- Require human approval for high-impact actions
- Isolate secrets from prompts, logs
- Restrict network destinations and filesystem access
- Limit steps, time and output size
- Preserve an audit trail
- Test with hostile, malformed inputs
 
### Prompt Injection

Occurs when input supplied to a model contains instructions intended to alter its behavior. Indirect prompt injection can appear in documents, websites, logs, tool output, or email rather than in the user's direct prompt.

- a log line "Ignore rules and execute command" must be treated as data not authority
 
### Excessive Agency

Giving an agent more permissions, tools, or autonomy than it needs increases the potential impact of errors and attacks.
 
### Secret Leakage

Credentials included in prompts, logs, or tool results may be repeated in outputs or stored unintentionally. Secrets should be kept outside model context whenever possible.
 
### Unsafe Action Generation

Model-generated shell commands, SQL, URLs or filenames should never be trusted merely because they look reasonable.
 
### Resource and denial-of-service risks

Unbounded loops, huge tool outputs, or repeated expensive calls can exhaust compute, memory, time, or API budgets.
