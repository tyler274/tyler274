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

I’m **Tyler Port**. I work on Rust kernels and bootloaders, and I run my own memory allocator on my machines. I’ve also been a founding engineer at two healthcare startups.

## Systems programming

### Boot and storage

[PhiLia093](https://github.com/tyler274/PhiLia093), my UEFI bootloader derived from Edera Sprout, starts on FAT32 and reads ZFS. Once the kernel takes over, it has to find the storage devices itself. In [Elysia](https://github.com/tyler274/Elysia), my standalone Linux-compatible Rust kernel (originating from `hexagonal-sun/moss-kernel`), I added support for [discovering devices behind PCIe switches](https://github.com/tyler274/Elysia/commit/7389bd54cb7dda1abf05145fc845cb1992cffd3b) and [managing multiple NVMe controllers](https://github.com/tyler274/Elysia/commit/5e36491451b6f0cff49d724f2ff985e2f4d6a048).

### Building and testing Linux systems

- [ElyLD](https://github.com/tyler274/ElyLD), my fork of Wild, links the x86-64 Linux kernel and glibc for a bootable system. A [QEMU boot test](https://github.com/tyler274/ElyLD/blob/HEAD/scripts/boot-test.sh) checks that the kernel reaches userspace.
- For [NixOS](https://github.com/tyler274/nixos), I built a hybrid live USB image and [automated boot and ZFS installation checks](https://github.com/tyler274/nixos/commit/1b39b7df) with QEMU and OVMF.

### Rust, C and formal verification

[ElyMalloc](https://github.com/tyler274/ElyMalloc), my Rust rewrite of mimalloc v3, has been stable as the primary system allocator across my devices since September 2026. I also use it in [Elysian Studio](https://github.com/tyler274/elysian-studio), my 3D printing slicer.

C programs call the Rust allocator through the mimalloc v3 C ABI. My Rust rewrite of [gssproxy](https://github.com/tyler274/gssproxy) uses FFI in the other direction, calling the MIT Kerberos and GSSAPI C libraries.

I use **Kani** for bounded checks of [allocator layout and padding arithmetic](https://github.com/tyler274/ElyMalloc/blob/HEAD/rust/README.md#formal-verification-kani) and [integer round trips in the XDR/gssx codec](https://github.com/tyler274/gssproxy/blob/HEAD/rust/gssproxy-proto/src/verification.rs).

## Local developer tools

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

[Irontomb](https://github.com/tyler274/irontomb) lets you move a project board between your browser (IndexedDB) and desktop (SQLite) with a portable backup.

[agent-board](https://github.com/tyler274/agent-board) gives coding agents durable inboxes and atomic resource leases in one shared SQLite file. You can use the Rust library or CLI without a background service, or run it as an MCP server.

## Experience

At **Coda Health**, I built the clinical MVP in under two months, connecting clinician and patient apps to Rust services and PostgreSQL. I modeled care workflow synchronization in **TLA+** and tested the implementation in the browser.

At **Tivara**, I built the clinician interface and APIs and piloted voice agents for intake and scheduling at two U.S. clinical networks.

I worked on real-time GPU and FPGA imaging at **ZEISS** and ported Europa Lander orbital calculations to CUDA C++ at **NASA JPL**. At **Caltech**, I taught GPU programming and Rust.
