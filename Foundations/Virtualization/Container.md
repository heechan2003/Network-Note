---
type: concept
domain: foundations
status: draft
aliases:
  - Containers
sources:
  - "https://man7.org/linux/man-pages/man7/namespaces.7.html"
  - "https://man7.org/linux/man-pages/man7/cgroups.7.html"
  - "https://docs.docker.com/get-started/docker-overview/"
  - "https://opencontainers.org/"
---

# Container
Isolated group of [[Foundations/Operating Systems/Process|processes]] that runs an application on a shared host kernel
- No guest OS kernel: Packages only the application and its dependencies (libraries, runtime, configuration)
- Patching by rebuild: container does not update itself unlike server configured for automatic updates
![[Container-img-20261002-211152.png]]

## Isolation
Host kernel provides isolation, low-level container runtime only configures it
- Container process is visible as an ordinary process from the host
- Weaker Isolation boundary than VMs: All containers share one host kernel

**Namespaces**
Kernel feature limiting what a process can see
- Each container normally gets its own [[Foundations/Operating Systems/Linux Networking#Network Namespace|network namespace]]
- Example: PID, network, mount, UTS(hostname), user namespaces

**Control groups (cgroups)**
Kernel feature limiting what a process can use
- Example: CPU, memory, I/O limits per container

## Container Image
Read-only layered package of an application filesystem plus metadata
- Built from text blueprint (e.g. Dockerfile)
- Stored in and pulled from a registry (e.g. Docker Hub or private registry)
- Image format and runtime behavior are standardized by the Open Container Initiative (OCI) (images built with one tool run on other compliant runtimes)
- Many containers can run from one image
- Container: Running instance of an image with a thin writable layer on top

## Container Execution
Running a container is split into layers / each layer hands the work to the one below until the container is running
![[Container-img-20261002-212737.png]]
- Orchestrator (e.g. Kubernetes) manages containers across many hosts by calling an engine or a high-level runtime on each host
- Layers are pluggable: The same engine or orchestrator can use different runtimes underneath

### Container Engine
Software that users work with to manage containers
- Usually a daemon that receives requests from a CLI or API client
- Manages images: Builds them, pulls them from and pushes them to registries
- Prepares the container's surroundings: Networking and storage
- Does not run containers itself / passes a container specification to a runtime
- Example: Docker

### Container Runtime
Software that actually runs containers split into two levels

**High-Level Runtime**
Manages the lifecycle of containers on one host
- Unpacks images, prepares each container's filesystem, starts, stops, and monitors containers
- Exposes the Container Runtime Interface (CRI), so an orchestrator can call it directly without an engine
- Engine and high-level runtime boundary is blurry: high-level runtime can run images on its own (sometimes called an engine)
- Example: containerd, CRI-O

**Low-Level Runtime**
Creates the running container
- Asks the kernel to create namespaces and cgroups, sets the unpacked image as the root filesystem, and starts the application process
- Follows the OCI runtime specification: one compliant low-level runtime can replace another
- Example: runc (default in most setups)

## Advantages
| Advantage    | Reason                                                                                          |
| ------------ | ----------------------------------------------------------------------------------------------- |
| Small        | Image holds only the application and dependencies, often megabytes instead of gigabytes         |
| Fast startup | Starting a container is starting a process on an already running kernel, usually under a second |
| Portability  | Image carries its dependencies, so it runs the same on any compatible host                      |
| Isolation    | A crashed container does not affect other containers                                            |
| Scalability  | Identical containers are added or removed quickly to scale out and in                           |
| Immutability | Changes are made by building a new image, not by modifying a running container                  |
