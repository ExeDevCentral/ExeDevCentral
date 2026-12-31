<div align="center">
  <img src="assets/hero-banner.svg" width="100%" alt="Exequiel Echevarría — Product & Systems Engineer 2D Blueprint" />

  <br/><br/>

  <a href="https://exepaginasweb.com" target="_blank"><img src="https://img.shields.io/badge/Website-ExePaginasWeb-081326?style=flat-square&logo=vercel&logoColor=38BDF8&labelColor=060D1A" alt="ExePaginasWeb" /></a>
  <a href="https://www.linkedin.com/in/exequiel-echevarria/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-Exequiel_Echevarr%C3%ADa-081326?style=flat-square&logo=linkedin&logoColor=38BDF8&labelColor=060D1A" alt="LinkedIn" /></a>
  <a href="https://cv-xi-swart.vercel.app" target="_blank"><img src="https://img.shields.io/badge/Resume-Interactive_CV-081326?style=flat-square&logo=read-the-docs&logoColor=34D399&labelColor=060D1A" alt="Interactive CV" /></a>
  <a href="mailto:Contacto@exepaginasweb.com"><img src="https://img.shields.io/badge/Email-Contacto@exepaginasweb.com-081326?style=flat-square&logo=gmail&logoColor=F59E0B&labelColor=060D1A" alt="Email" /></a>
</div>

---

### About

I build **multi-tenant B2B web applications**, **AI-assisted workflows**, and **hardened Linux systems** — focusing on clear architectural boundaries, database-enforced invariants, and automated verification.

- **Multi-Tenant SaaS & Data Integrity:** Production apps on **Next.js 16, React 19, TypeScript, and PostgreSQL (Supabase)** using Row Level Security (RLS), RPCs, `EXCLUDE USING gist` constraints, integer-cent billing, and HMAC-verified webhooks (PayPal / Svix).
- **AI Workflows & Quality Gates:** Streaming LLM integrations (**Vercel AI SDK**) paired with automated import-boundary checks, **Vitest** domain invariants, and **Playwright + axe-core** E2E verification.
- **Security by Default:** SSR/PKCE auth flows, strict RBAC, rate limiting, audit trails, and CCNA-level networking fundamentals.
- **Linux & Low-Level Engineering:** Daily-driver **EndeavourOS (Arch Linux)** workstation tuned down to `systemd-boot` + `dracut` dual UKI, `sched_ext` (`scx_lavd`), AppArmor/firewalld hardening, plus **C** networking tools and upstream **Mesa RADV** bug triage.

---

### System Architecture Blueprint

<div align="center">
  <img src="assets/stack-architecture.svg" width="100%" alt="System Architecture 2D Blueprint" />
</div>

---

### Selected Public Work

| Project | Links | Domain | Real Implementation Highlights |
| :--- | :--- | :--- | :--- |
| **ExePaginasWeb** | [Code](https://github.com/ExeDevCentral/ExePaginasweb) · [Live](https://exepaginasweb.com) | Multi-Tenant B2B SaaS | Next.js 16, TypeScript, PostgreSQL RLS (20+ migrations), SLA ticketing via RPC, PayPal/Svix HMAC webhooks, Vercel AI SDK, Vitest + Playwright + axe-core. |
| **linux-escritorio-bitacora** | [Code](https://github.com/ExeDevCentral/linux-escritorio-bitacora) | Linux Systems Engineering | Public engineering logbook on **EndeavourOS (Arch)**: Kernel 7.x + LTS dual UKI (`dracut`), `scx_lavd`, 8-layer TITAN hardening, `TCP BBR` + DoT, and Mesa RADV `#16959` triage. |
| **AirForge** | [Code](https://github.com/ExeDevCentral/AirForge) | Linux Networking (C) | Low-level **C** utility turning a Linux PC or USB adapter into a Wi-Fi AP/gateway with automated driver patching, terminal QR HUD, and live traffic analytics. |
| **portalNoticias** | [Code](https://github.com/ExeDevCentral/portalNoticias) | Real-Time Publishing | News ingestion & publishing engine built with **Next.js SSR**, **SQLite WAL**, Server-Sent Events (SSE), and automated test coverage. |
| **RatioPrima** | [Code](https://github.com/ExeDevCentral/RatioPrima) | Interactive 3D / Math | Interactive 3D mathematics and formal reasoning platform built with **TypeScript** and **WebGL** (Level 0 to Pre-Engineering). |
| **sportmanager-playhub** | [Code](https://github.com/ExeDevCentral/sportmanager-playhub) · [Live](https://sportmanager-playhub.vercel.app) | Scheduling & Booking | PostgreSQL `EXCLUDE USING gist` anti double-booking constraints + custom 3-theme 60-30-10 sports dashboard (Pistacho, Wimbledon, Megathlon). |
| **Bilex** | [Code](https://github.com/ExeDevCentral/Bilex) · [Live](https://bilex-tau.vercel.app) | Local OCR & PDF | Browser-native **WebAssembly Tesseract OCR** pipeline with client-side language detection and synchronized bilingual viewport. |
| **OwlEyeEngine** | [Code](https://github.com/ExeDevCentral/OwlEyeEngine) · [Live](https://owl-eye-engine.vercel.app) | Defensive Telemetry | System monitoring and batch automation engine in **Python / C++** with AI-assisted classification and network telemetry. |

---

### Engineering Principles

- **Enforce invariants at the lowest reliable layer:** Tenant isolation lives in PostgreSQL **RLS**, double-booking prevention lives in **`EXCLUDE USING gist`**, and money uses **integer/BigInt cents** — never floats.
- **Keep domain logic pure and testable:** Business rules stay decoupled from UI frameworks and database drivers, checked by fast unit/E2E feedback loops.
- **Ship with observability and accessibility:** Production apps run with **Sentry**, **PostHog**, strict TypeScript, and **axe-core** gates.
- **Debug all the way down:** Comfortable inspecting `dmesg`/`journalctl`, packet captures, and filing reproducible upstream bug reports.

---

### Linux Workstation & Kernel Lab

<div align="center">
  <a href="https://github.com/ExeDevCentral/linux-escritorio-bitacora">
    <img src="assets/workstation-blueprint.svg" width="100%" alt="Linux Workstation and Kernel Lab 2D Blueprint" />
  </a>
</div>

---

### GitHub Telemetry

<div align="center">
  <img height="176" src="assets/github-stats.svg" alt="ExeDevCentral GitHub Telemetry" />
  <img height="176" src="assets/top-langs.svg" alt="ExeDevCentral Language Distribution" />
</div>

---

<div align="center">
  <strong>Open to Remote Product Engineer &amp; Full-Stack Systems Engineer roles</strong><br/>
  <sub>Based in Rosario, Argentina (<code>UTC-3</code> — full overlap with US East/Central, partial overlap with EU) · Founder of <a href="https://exepaginasweb.com">ExePaginasWeb</a> · Systems Analyst Student</sub>
</div>

<!-- Última revisión: 2026-12-30 17:55 ART -->
