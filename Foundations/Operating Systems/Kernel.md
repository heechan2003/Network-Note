---
type: concept
domain: foundations
status: draft
---

# Kernel
![[Operating System Fundamentals-img-20260817-140155.png]]
Diagram distinguishing responsibilities and step under same CPU physical processor
### Execution Mode
User Mode: Application, ordinary library code with safe, restricted operations
Kernel Mode: Core OS code running with elevated privilege

## Kernel Entry
**Mechanism**
1. Event occurs
2. Preserve restart PC and prior status
3. Enter Kernel at a valid entry point
4. Identify cause and run handler
5. Update relevant OS or device state
6. Execute Protected return
7. Restore prior mode and resume

### Interrupt
Controller's signal caused by external hardware
- Asynchronous (external device can report it between otherwise unrelated instructions)
- Interrupt handler: kernel code that responds
- e.g. Timer expires or device finishes

![[Kernel-img-20260817-143910.png]]

### Deliberate Trap
Current instruction intentionally requests entry/kernel work
- Synchronous (event follows directly from current instruction) and intentional
- e.g. System-call instruction

1. application deliberately executes special instruction
2. CPU saves return state and enters kernel mode at system-call entry point
3. kernel handler determines the requested service and performs permitted work
4. protected return restores user mode and resumes application

### Exception
Current instruction encounters condition
- Synchronous
- e.g. Invalid Memory Access


