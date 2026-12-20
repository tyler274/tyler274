<p align="center">
  <a href="https://dabney.moe"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <img width="100%" src="./assets/hero-light.svg" alt="Tyler Port. Rust kernels and GPU computing. Founding engineer at two healthcare startups. Caltech CS, ZEISS, NASA JPL.">
  </picture></a>
</p>

<p align="center">
  <a href="https://dabney.moe"><b>Portfolio</b></a> &nbsp; / &nbsp;
  <a href="https://dabney.moe/resume.pdf"><b>Résumé</b></a> &nbsp; / &nbsp;
  <a href="https://www.linkedin.com/in/tyler-port-9a795455/"><b>LinkedIn</b></a> &nbsp; / &nbsp;
  <a href="mailto:tp@dabney.moe"><b>Email</b></a>
</p>

## The Elysian systems stack

How does a machine find its storage before the kernel starts? In my fork of [Sprout](https://github.com/tyler274/sprout), the UEFI bootloader starts on FAT32 and reads ZFS. Once the kernel takes over, it has to find the devices again.

- **[moss](https://github.com/tyler274/moss-kernel)** · I extended this Rust kernel fork to [discover devices behind PCIe switches](https://github.com/tyler274/moss-kernel/commit/7389bd54) and [manage multiple NVMe controllers](https://github.com/tyler274/moss-kernel/commit/5e364914).
- **[NixOS](https://github.com/tyler274/nixos)** · I built a hybrid live USB image and [automated boot and ZFS installation checks](https://github.com/tyler274/nixos/commit/1b39b7df) with QEMU and OVMF.
- **[ElyLD](https://github.com/tyler274/ElyLD)** · My fork of Wild can patch an existing ELF binary in place on an incremental link.
- **[ElyMalloc](https://github.com/tyler274/ElyMalloc)** · A Rust allocator that exposes the mimalloc v3 C ABI. I also use it in [Elysian Studio](https://github.com/tyler274/elysian-studio), my Rust slicer for 3D printing.

## Founding engineering

**Coda Health** · As founding senior software engineer, I built the clinical MVP in under two months. I connected clinician and patient apps to Rust services, PostgreSQL, and mobile health data.

**Tivara** · As founding software engineer, I built the clinician interface and APIs and ran voice agent pilots for intake and scheduling at two U.S. clinical networks.

## Tools for working locally

<p align="center">
  <a href="https://github.com/tyler274/irontomb"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/irontomb-dark.svg">
    <img width="49%" src="./assets/irontomb-light.svg" alt="Irontomb, a local project board">
  </picture></a>
  <a href="https://github.com/tyler274/agent-board"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/agent-board-dark.svg">
    <img width="49%" src="./assets/agent-board-light.svg" alt="agent-board, local agent coordination">
  </picture></a>
</p>

[Irontomb](https://github.com/tyler274/irontomb) keeps a project board in IndexedDB in the browser or SQLite on desktop. A portable backup moves the board between them.

[agent-board](https://github.com/tyler274/agent-board) gives agents durable inboxes and atomic resource leases through a Rust library, CLI, or MCP server. The agents share one SQLite file. No background service is required.

## Parallel computing

At **ZEISS**, I worked on real-time GPU and FPGA imaging. At **NASA JPL**, I ported Europa Lander orbital calculations to CUDA C++. I taught GPU programming and Rust at **Caltech**.
