<div align="center">
  <img src="assets/hero-banner.svg" width="100%" alt="Exequiel Echevarría — Product & Systems Engineer" />

  <br/><br/>

  <a href="https://exepaginasweb.com" target="_blank"><img src="https://img.shields.io/badge/Website-ExePaginasWeb-111827?style=flat-square&logo=vercel&logoColor=white&labelColor=0B0F19" alt="ExePaginasWeb" /></a>
  <a href="https://www.linkedin.com/in/exequiel-echevarria/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-Exequiel_Echevarr%C3%ADa-111827?style=flat-square&logo=linkedin&logoColor=38BDF8&labelColor=0B0F19" alt="LinkedIn" /></a>
  <a href="https://cv-xi-swart.vercel.app" target="_blank"><img src="https://img.shields.io/badge/Resume-Interactive_CV-111827?style=flat-square&logo=read-the-docs&logoColor=34D399&labelColor=0B0F19" alt="Interactive CV" /></a>
  <a href="mailto:Contacto@exepaginasweb.com"><img src="https://img.shields.io/badge/Email-Contacto@exepaginasweb.com-111827?style=flat-square&logo=gmail&logoColor=F87171&labelColor=0B0F19" alt="Email" /></a>
</div>

---

### About

I design and ship **multi-tenant B2B SaaS products**, **AI-native workflows**, and **hardened Linux systems** — built end-to-end with strict architectural boundaries, security by default, and automated verification.

- **Multi-Tenant SaaS & Data Isolation:** Production systems on **Next.js 16, React 19, TypeScript, and PostgreSQL (Supabase)** using Row Level Security (RLS), RPCs, triggers, sequential billing, and HMAC-verified webhooks (PayPal / Svix).
- **AI-Native Engineering & Quality Gates:** Production LLM integrations (**Vercel AI SDK**) backed by automated architecture guardrails (`audit:imports`, secret scanning), agent evals, **Vitest**, and **Playwright + axe-core** E2E suites.
- **Security by Default (AppSec):** SSR/PKCE auth flows, strict CORS/XSS hardening, rate limiting, full administrative audit trails, and CCNA-level networking fundamentals.
- **Linux Systems Engineering (Arch / EndeavourOS):** Daily-driver kernel and scheduler tuning (`sched_ext` `scx_lavd`), `systemd-boot` + `dracut` UKI setups, 8-layer desktop hardening (`AppArmor`, `firewalld`, DNS-over-TLS, `TCP BBR`), and upstream Mesa/RADV bug triage.

---

### Core Stack & Architecture

<div align="center">
  <img src="assets/stack-architecture.svg" width="100%" alt="Core Stack & Systems Architecture" />
</div>

---

### Selected Production & Systems Work

| Project | Links | Domain | Architecture & Highlights |
| :--- | :--- | :--- | :--- |
| **ExePaginasWeb** | [Code](https://github.com/ExeDevCentral/ExePaginasweb) · [Live](https://exepaginasweb.com) | B2B Multi-Tenant SaaS | Next.js 16, TypeScript, PostgreSQL RLS (20+ migrations), SLA ticketing via RPC, sequential billing on PayPal/Svix webhooks, Vercel AI SDK, Vitest + Playwright + axe-core. |
| **linux-escritorio-bitacora** | [Code](https://github.com/ExeDevCentral/linux-escritorio-bitacora) | Linux Systems Engineering | Forensic engineering logbook on **EndeavourOS (Arch)**: Kernel 7.3 + LTS dual UKI (`dracut`), `scx_lavd`, 8-layer TITAN hardening, `TCP BBR` + DoT, and upstream **Mesa RADV `#16959`** triage. |
| **AirForge** | [Code](https://github.com/ExeDevCentral/AirForge) | Linux Networking (C) | Low-level **C** networking tool turning a Linux host or USB adapter into an enterprise-grade Wi-Fi AP/gateway with automated driver patching, QR HUD, and live traffic analytics. |
| **OwlEyeEngine** | [Code](https://github.com/ExeDevCentral/OwlEyeEngine) · [Live](https://owl-eye-engine.vercel.app) | Security & Telemetry | Low-level defensive system monitoring and batch processing pipeline in **Python / C++** with AI-assisted classification and network telemetry. |
| **RESTOai** | [Code](https://github.com/ExeDevCentral/RESTOai) · [Live](https://kobe-sand.vercel.app) | Multi-Tenant POS Kernel | Zero-float 64-bit integer monetary math, FEFO inventory control, KDS, blind "Z" cash reconciliation, and 67 Vitest domain invariants. |
| **sportmanager-playhub** | [Code](https://github.com/ExeDevCentral/sportmanager-playhub) · [Live](https://sportmanager-playhub.vercel.app) | Scheduling & Booking | PostgreSQL `EXCLUDE USING gist` database-level anti-double-booking constraints and deterministic simulation. |
| **Bilex** | [Code](https://github.com/ExeDevCentral/Bilex) · [Live](https://bilex-tau.vercel.app) | Local OCR & Ingestion | Browser-native WebAssembly Tesseract OCR pipeline, client-side n-gram language detection, and synchronized side-by-side reader. |
| **Chispa32** | [Code](https://github.com/ExeDevCentral/chispa32) · [Live](https://chispa32.vercel.app) | Embedded / IoT | ESP32/ESP8266 diagnostic workbench backed by Supabase RLS state machines and Telegram webhook alerts. |

---

### How I Engineer

- **Enforce invariants at the right layer:** Multi-tenant isolation lives in PostgreSQL **RLS**, double-booking prevention lives in **`EXCLUDE USING gist`**, and financial calculations use **integer/BigInt cents** — never floating point.
- **Keep domain logic pure and testable:** Core business rules stay decoupled from UI frameworks and database drivers, guarded by automated import-boundary checks and fast unit/E2E feedback loops.
- **Ship with observability and accessibility:** Production apps ship with structured error tracking (**Sentry**), product analytics (**PostHog**), strict TypeScript, and **axe-core** accessibility gates.
- **Debug down to the kernel when needed:** Comfortable reading stack traces, `dmesg`/`journalctl`, packet captures, and filing reproducible upstream bug reports.

---

### Linux Workstation & Kernel Lab

Documented publicly in [**linux-escritorio-bitacora**](https://github.com/ExeDevCentral/linux-escritorio-bitacora):

```text
OS / Desktop   EndeavourOS (Arch Linux) · KDE Plasma 6 (Wayland) · Zsh
Kernel / Boot  7.3.x + LTS dual UKI via systemd-boot + dracut (root=UUID guard)
Scheduling     sched_ext (scx_lavd) + ananicy-cpp + /dev/ntsync + ZRAM
Hardening      8-layer TITAN suite · AppArmor · firewalld DROP · DNS-over-TLS · TCP BBR
Hardware/GPU   AMD Ryzen 5 8500G + Radeon 740M (Mesa RADV) · Upstream Mesa #16959 triage
```

---

### GitHub Activity

<div align="center">
  <img height="168" src="assets/github-stats.svg" alt="ExeDevCentral GitHub Stats" />
  <img height="168" src="assets/top-langs.svg" alt="ExeDevCentral Top Languages" />
</div>

---

<div align="center">
  <strong>Open to Remote Product Engineer &amp; Full-Stack Systems Engineer roles</strong><br/>
  <sub>Based in Rosario, Argentina (<code>UTC-3</code> — full overlap with US East/Central, partial overlap with EU) · Founder of <a href="https://exepaginasweb.com">ExePaginasWeb</a> (2025) · Systems Analyst Student</sub>
</div>

<!-- Última revisión: 2026-12-25 09:06 ART -->
