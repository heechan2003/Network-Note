---
type: concept
domain: foundations
status: reviewed
aliases:
  - Random Access Memory
---

# Random Access Memory (RAM)
Volatile (content lost when power removed) working storage for data and instructions that the CPU is using or needs to access quickly.
* Address: Identifies location in memory
* Value: data stored at that location
* Pointer: value that contains or represents a memory address

## Stack
A region of memory used to managed active function calls
- Each function call gets a stack frame, which can store local variables, arguments, saved registers and the return address
- [[Foundations/Computer Hardware/CPU#Registers|Stack Pointer]]: CPU register that stores address of current active end of stack

## Memory
### Parity Memory
Memory with additional parity bit
- Detects some bit errors but cannot correct them.
 
### Error Correction Code (ECC)
Uses an error-correcting code to detect and, depending on the code, correct memory errors. Common server memory can correct single-bit errors and detect many multi-bit errors.
 
### Multi-channel memory
Uses independent memory channels to increase aggregate bandwidth when supported by the memory controller and populated in a compatible configuration.
![[Attachments/Foundations/RAM/Exported image 20260724102857-0.png|609]]
