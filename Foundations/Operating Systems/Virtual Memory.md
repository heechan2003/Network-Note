---
type: concept
domain: foundations
status: draft
---

# Virtual Memory
## Paging
Each process's virtual address is divided into equally sized pages, with page size equal to RAM divided equal-sized frame size
- `virtual page 0 -> physical frame 9`

## Virtual Address
Set of addresses the instructions generate inside current process's address space
- Page Size: Number of bytes in one page and one frame; normally power of two
- Virtual Page Number (VPN): High part of virtual address; identifies virtual page
- Page Offset: Low part of an address; identifies a byte within a page

```
virtual address:
[ which page? | which byte inside that page? ]
     VPN               offset

4 KiB page size
4 KiB = 2^12 bytes

VA bits     = 32
Offset bits = 12
VPN bits    = 32 - 12 = 20
```

## Memory Management Unit (MMU)
Takes virtual address, looks up physical frame contains that virtual page, and then builds the physical address

```
VA = 0x12345ABC
VPN    = 0x12345
offset = 0xABC
Last 12 bits / 3 hex digits are offset

MMU Does

Virtual address:
[ 0x12345 | 0xABC ]
      ↓
 page-table lookup
      ↓
Physical address:
[ 0x2A7   | 0xABC ] / PA = 0x2A7ABC
```

## Page Table
 Each process has own page table, same virtual address can lead to different PFN
### Page Table Entry (PTE)
Entry inside a page table, tells MMU what to do with a virtual page
```
PTE[0x12345]:
    present = 1
    read    = 1
    PFN     = 0x2A7
```
- Present/Valid bit: whether page is usable/resident
- Permission bit: read/write/execute allowed
- Referenced bit: has this page been accessed
- Dirty bit: has this page been written to

### Flat Page Table
Creates PTE for every possible virtual page, even pages the process never uses
```
32-bit VA
4 KiB pages → 12 offset bits

VPN bits = 32 - 12 = 20
2^20 = 1,048,576 possible virtual pages
1,048,576 × 4 bytes (PTE size) = 4 MiB
```

### Multi-level Page Table
Split VPN with multiple indexes
- Lower-level table is not created unless region is actually used
- More level : More work/memory access
```
Virtual address:
[ PT1: 10 bits | PT2: 10 bits | offset: 12 bits ]
PT1: which group?
PT2: which page inside the group?
```

**Translation**
```
VA = 0x00403ABC
PT1 = 1
PT2 = 3
offset = 0xABC

root[1]
   ↓
second-level table
   ↓
second[3]
   ↓
PFN = 0x155

PFN    = 0x155
offset = 0xABC

PA = 0x155ABC
```

### Inverted and Hashed Page Table
One entry per physical frame
- Works more from physical-memory
```
(process, VPN)
      ↓
    hash
      ↓
find PFN

PFN 0 → belongs to process A, VPN 3
PFN 1 → belongs to process C, VPN 9
PFN 2 → belongs to process A, VPN 20
...
```