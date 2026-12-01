<div align="center">
  <img src="assets/hero-banner.svg" width="100%" alt="Exequiel Echevarría — Product & Systems Engineer" />

  <br/><br/>

  <a href="https://exepaginasweb.com" target="_blank"><img src="https://img.shields.io/badge/Website-ExePaginasWeb-111827?style=flat-square&logo=vercel&logoColor=white&labelColor=0B0F19" alt="ExePaginasWeb" /></a>
  <a href="https://www.linkedin.com/in/exequiel-echevarria/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-Exequiel_Echevarr%C3%ADa-111827?style=flat-square&logo=linkedin&logoColor=38BDF8&labelColor=0B0F19" alt="LinkedIn" /></a>
  <a href="https://cv-xi-swart.vercel.app" target="_blank"><img src="https://img.shields.io/badge/CV-Interactive_Resume-111827?style=flat-square&logo=read-the-docs&logoColor=34D399&labelColor=0B0F19" alt="CV" /></a>
  <a href="mailto:Contacto@exepaginasweb.com"><img src="https://img.shields.io/badge/Email-Contacto@exepaginasweb.com-111827?style=flat-square&logo=gmail&logoColor=F87171&labelColor=0B0F19" alt="Email" /></a>
</div>

---

### Engineering Focus

I build production **B2B SaaS systems**, **AI-native workflows**, and **hardened Linux environments** with an emphasis on architectural boundaries, security by default, and deterministic verification.

- **Multi-Tenant SaaS & Data Isolation:** End-to-end systems on **Next.js 16, React 19, TypeScript, and PostgreSQL (Supabase)** using Row Level Security (RLS), RPCs, triggers, sequential billing, and verified webhooks (PayPal / Svix).
- **AI-Native Engineering & Guardrails:** Production LLM integrations (**Vercel AI SDK**) paired with physical architecture guardrails (`audit:imports`, secret scanning), automated agent evals, **Vitest**, and **Playwright + axe-core** E2E checks.
- **Security by Default (AppSec):** Auth SSR/PKCE, strict CORS/XSS hardening, rate limiting, full administrative Audit Logs, and CCNA-level networking fundamentals.
- **Linux Systems Engineering (Arch / EndeavourOS):** Daily-driver kernel/scheduler tuning (`sched_ext` `scx_lavd`), `systemd-boot` + `dracut` UKI setups, 8-layer desktop hardening (`AppArmor`, `firewalld`, DNS-over-TLS, `TCP BBR`), and upstream GPU/Mesa bug triage.

---

### Core Stack & Architecture

<div align="center">
  <img src="assets/stack-architecture.svg" width="100%" alt="Core Stack & Systems Architecture" />
</div>

---

### Selected Production & Systems Work

| Project | Domain | Key Technical Details |
| :--- | :--- | :--- |
| [**ExePaginasWeb**](https://github.com/ExeDevCentral/ExePaginasweb) | B2B Multi-Tenant SaaS | Next.js 16, TypeScript, PostgreSQL RLS (20+ migrations), SLA contracts, sequential invoicing via PayPal/Svix webhooks, Vercel AI SDK, Vitest + Playwright + axe-core. |
| [**linux-escritorio-bitacora**](https://github.com/ExeDevCentral/linux-escritorio-bitacora) | Linux Systems Engineering | Forensic engineering logbook on **EndeavourOS (Arch)**: Kernel 7.3 + LTS UKI (`dracut`), `scx_lavd`, 8-layer TITAN security hardening, `TCP BBR` + DoT, and upstream **Mesa RADV `#16959`** bug triage. |
| [**AirForge**](https://github.com/ExeDevCentral/AirForge) | Linux Networking (C) | Low-level **C** networking utility to turn a Linux host or USB adapter into an enterprise-grade wireless access point / gateway. |
| [**OwlEyeEngine**](https://github.com/ExeDevCentral/OwlEyeEngine) | Security & Automation | Low-level system monitoring and batch processing pipeline in **Python / C++** with applied AI classification and network telemetry. |
| [**RESTOai**](https://github.com/ExeDevCentral/RESTOai) | Multi-Tenant POS Kernel | Zero-float 64-bit integer monetary arithmetic, FEFO inventory tracking, KDS, blind "Z" reconciliation, and 67 Vitest domain invariants. |
| [**sportmanager-playhub**](https://github.com/ExeDevCentral/sportmanager-playhub) | Scheduling & Booking | PostgreSQL `EXCLUDE USING gist` database-level anti-double-booking constraints and deterministic simulation. |
| [**Bilex**](https://github.com/ExeDevCentral/Bilex) | Local OCR & Ingestion | WebAssembly Tesseract OCR pipeline, client-side n-gram language detection, and dual-stream alignment. |
| [**Chispa32**](https://github.com/ExeDevCentral/chispa32) | Embedded / IoT | ESP32/ESP8266 diagnostic workbench backed by Supabase RLS state machines and Telegram webhooks. |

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
  <sub>Founder of <a href="https://exepaginasweb.com">ExePaginasWeb</a> (2025) · Systems Analyst Student · Open to Remote Product / Software Engineering roles &amp; B2B SaaS architecture.</sub>
</div>
