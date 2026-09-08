---
type: concept
domain: foundations
status: draft
---

# Process
One running instance of a program (passive code stored in a file) together with everything needed to manage it
- Opening one calculator program twice creates two processes from one program

## OS Process Record
Process combines four kinds of state

| Category         | Function                                      | Example                                      |
| ---------------- | --------------------------------------------- | -------------------------------------------- |
| Address Space    | Holds process's instructions and working data | Code, data, heap, user stack                 |
| Execution State  | Identifies exactly where execution can resume | Registers, PC, SP                            |
| Resources        | Records what the process owns or may use      | Open files, identifiers, permissions         |
| Scheduling State | Let OS manage CPU access                      | Running/Ready/Blocked, priority, queue links |
**Process Control Block (PCB)**: Kernel record that identifies process and stores this management information or pointers to it
- Address space not copied into PCB, refers to process's memory representation

## Multiprogramming
Several processes available and interleaves execution
- On one core only one is running at an instant
- Concurrency through interleaving

### Process States
Running: Currently executing on a CPU
Ready: Able to execute, waiting for a CPU
Blocked: Unable to execute until an event or resource becomes available

![[Process-img-20260817-160017.png]]

### Scheduling
**Scheduler**
Part of the operating system that decides which ready process gets to use the CPU next
- Low Level Switch Routine: Mechanism used under scheduler,  save old register/SP and restore selected context

**Queue**
Ready queue contains process that could run but doesn't have CPU
- Scheduler selects from the queue
- Blocked process wait elsewhere, often in separate wait queues for particular events
![[Process-img-20260817-160352.png]]

### CPU Give Up
**Cooperative**
Process blocks, exits, or voluntarily yields
- Simple, but a non-yielding process can monopolize the CPU

**Preemptive**
The OS can interrupt and move the process to ready
- Prevents one process from keeping the CPU indefinitely

### Context Switching
Process's context is the saved execution state required to pause and later resume it correctly
- Includes relevant registers, PC and SP, kernel-stack state, process specific memory-management state
- management work performed by CPU

**Process**
1. Enter Kernel
2. Save old context
3. Update state and queues
4. Scheduler chooses next
5. Restore next context
6. Resume selected process
