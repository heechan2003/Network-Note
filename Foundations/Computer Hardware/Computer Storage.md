---
type: concept
domain: foundations
status: reviewed
aliases:
  - Storage
---

# Computer Storage
## HDD (Hard Disk Drives)
Non-volatile magnetic storage with rotating platters and moving read/write heads.
 
### AHCI (Advanced Host Controller Interface)
AHCI is a host-controller programming interface commonly used with SATA devices; it does not define the link speed.

## SSD (Solid State Drives)
Non-volatile storage with no moving read/write heads. SSD latency and throughput are generally better than HDD performance, but depend on the device and interface.
 
### PCIe storage interfaces
PCI Express (PCIe) connects devices to the processor or chipset. Link throughput depends on both the PCIe generation and the negotiated lane width, such as x1, x4, or x16.
 
### NVMe (Non-volatile Memory Express)
NVMe is a storage protocol designed for non-volatile memory. It is commonly transported over PCIe and is also used over network fabrics; it does not have one fixed data rate.

## SATA (Serial Advanced Technology Attachment)
Computer interface used to connect storage devices to motherboard

![[Attachments/Foundations/Computer Storage/Exported image 20260724102907-0.png|CLR CMOS SHORT CLEAR CMOS OPEN NORMAL MMMEDDE 14 1...]]

| SATA generation | Raw signalling rate |
| --------------- | ------------------: |
| SATA 1.5 Gb/s   |            1.5 Gb/s |
| SATA 3 Gb/s     |              3 Gb/s |
| SATA 6 Gb/s     |              6 Gb/s |

### Power Connector
Longer 15-pin connector used to supply power to the drive
 
### Data Connector
A smaller, 7-pin connector used for data transfer between the drive and the motherboard
 
### eSATA
![[Attachments/Foundations/Computer Storage/Exported image 20260724102909-1.png|SATA eSATA L]]

External SATA (eSATA) connects compatible external storage through an eSATA cable and connector.
