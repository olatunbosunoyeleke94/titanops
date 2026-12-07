# TitanOps Infrastructure Baseline

## Host
- Device: Lenovo ThinkCentre M720q
- OS: Linux Mint 22.3
- Kernel: 6.8.0-101-generic
- CPU: Intel Core i5-9400T
- CPU cores: 6
- RAM: 8 GB
- Virtualization: Intel VT-x / KVM

## Storage
- Root: 219 GB ext4
- Root utilization at assessment: 99%
- External workspace: LaCie 1.8 TB exFAT
- External available capacity at assessment: 739 GB

## Container infrastructure
- Docker Engine: 29.1.3
- Existing workloads include Brave Bitcoin Pay,
  Telecom SMS Platform and n8n.
- Existing Docker workloads must remain isolated
  from TitanOps.

## Networking
- Tailscale installed
- Docker bridge networking active
- TitanOps API: 127.0.0.1:8091

## Resource policy
- API memory limit: 256 MB
- API CPU limit: 1 CPU
- Container runs as non-root
- Read-only root filesystem
- No additional Linux capabilities

## Storage policy
- Source code and documentation reside on LaCie.
- Docker image and container storage remain on
  the existing Docker data root.
- No destructive cleanup of existing workloads.

## Known limitations
- External filesystem is exFAT.
- Root filesystem requires future capacity management.
- Deployment must be tested for external-drive availability.
