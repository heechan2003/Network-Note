---
type: concept
domain: cloud
status: reviewed
aliases:
  - HPC
  - High Performance Computing
---

# High Performance Computing on AWS

Used for workloads requiring massive compute power

- ML/Deep Learning, Genomics, Financial Risk analysis, ...

## EC2 Compute Optimized

Used for CPU-intensive workloads

## GPU Instances

ML/DL, AI training

## Spot Instances

Used to reduce HPC costs

## Networking

Cluster Placement Group

- Places EC2 instances close together within an AZ

## Enhanced Networking (ENA)

Enhanced EC2 networking

- Higher bandwidth
- Lower latency
- higher packets per second

## Elastic Fabric Adapter (EFA)

Inter-node communication

- Ultra-low latency
- HPC Communication
- MPI (Message Passing Interface)

## Storage

Instance Store

- High-performance ephemeral storage available on supported EC2 instance types;
  data is lost when the instance store is stopped, hibernated, or terminated

## Orchestration

AWS Batch: Large-scale batch jobs

- Automatically provisions compute
- Supports multi-node parallel jobs on supported compute environments; verify
  current instance and networking constraints

## ParallelCluster

Open-source tool for deploying HPC clusters on AWS

- Creates and manages HPC Cluster

## Cluster Placement Group

Placement strategy for low-latency high-throughput EC2 communication in one AZ
