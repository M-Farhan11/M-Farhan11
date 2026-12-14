<div align="center">

<img src="./assets/header.svg" alt="Muhammad Farhan Bhatti — Full-Stack &amp; Blockchain Developer" width="100%"/>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=20&duration=3000&pause=1000&color=2563EB&center=true&vCenter=true&width=640&lines=Founder+%40+Finanspiro+%E2%80%94+live+SaaS+in+production;185k+lines+%C2%B7+67+tables+%C2%B7+2%2C800%2B+tests+%E2%80%94+built+solo;FastAPI+%C2%B7+Next.js+%C2%B7+PostgreSQL+%C2%B7+Solana+%C2%B7+EVM;Open+to+remote+roles+with+international+teams)](https://finanspiro.com)

[![Website](https://img.shields.io/badge/Finanspiro-finanspiro.com-2563eb?style=for-the-badge&logo=googlechrome&logoColor=white)](https://finanspiro.com)
[![Email](https://img.shields.io/badge/Email-bhatti.fani123%40gmail.com-0f172a?style=for-the-badge&logo=gmail&logoColor=white)](mailto:bhatti.fani123@gmail.com)
![Location](https://img.shields.io/badge/Islamabad-Pakistan-16a34a?style=for-the-badge&logo=googlemaps&logoColor=white)
![Status](https://img.shields.io/badge/Open%20to-Remote%20Work-f59e0b?style=for-the-badge)

</div>

---

## 👋 About

```json
{
  "name": "Muhammad Farhan Bhatti",
  "role": "Full-Stack & Blockchain Developer",
  "location": "Islamabad, Pakistan",
  "education": {
    "degree": "BS Software Engineering",
    "university": "COMSATS University Islamabad",
    "semester": 5
  },
  "currently": {
    "founder_of": "Finanspiro",
    "building": ["Finanspiro (live SaaS)", "Sentry Launch Bot", "Solana dapps"],
    "learning": ["Solana", "Anchor"]
  },
  "approach": "Solo developer who ships production software, not portfolio demos",
  "owns_end_to_end": ["database schema", "backend", "frontend", "servers", "CI/CD"],
  "blockchain": ["EVM L2s", "Solana / Anchor"],
  "workflow": {
    "ai_assisted": true,
    "tools": ["Claude Code", "scoped prompt files", "maintained project-state reference"],
    "goal": "Move fast without losing architectural control"
  },
  "open_to": "Remote roles with international teams"
}
```

---

## 🚀 Featured Work

### 🧾 [Finanspiro](https://finanspiro.com) — Founder & Solo Developer
> Multi-tenant SaaS accounting and FBR e-invoicing platform for Pakistani CA firms, small businesses and NGOs. **Live in production.**

| | |
|---|---|
| **Scale** | ~185k lines · 67 PostgreSQL tables · 120 Alembic migrations · 340+ REST endpoints · 2,800+ pytest tests + Playwright E2E |
| **Accounting core** | Double-entry ledger, 5 voucher types, configurable approval ladder, immutable GL, reversal-only corrections, full audit log |
| **Reporting** | Trial Balance, General Ledger, IFRS statements, aged receivables/payables, Excel + PDF export |
| **FBR integration** | End-to-end e-invoicing API: scenario validation, payload building, QR codes, recovery of unknown-outcome submissions |
| **Security** | Org-scoped queries, per-org subdomains, 7-role RBAC, TOTP step-up, Argon2id, rotating HttpOnly refresh cookies |
| **Ops** | GitHub Actions CI/CD, Docker + Nginx on Hetzner, k6 load testing, AES-256 encrypted B2 backups |

**Stack:** `FastAPI` `SQLAlchemy 2.0 async` `PostgreSQL` `Redis` `Next.js` `TypeScript` `Docker`

### 🤖 Sentry Launch Bot — Real-time on-chain alerts for Telegram
> Watches a token launchpad on two EVM L2 chains and posts a launch card to Telegram the moment a token deploys, then tracks price milestones.

- Reorg-safe, checkpointed `viem` listener; decodes events through EIP-1967 proxies
- **Exactly-once announcements** on top of at-least-once delivery (`INSERT … ON CONFLICT`, send-queue)
- Prices tokens straight from **Uniswap V4 pool state** (`sqrtPriceX96`, fixed-point bigint math)
- 460+ Vitest tests · systemd deploy · nightly `pg_dump` backups

**Stack:** `TypeScript` `Node.js` `viem` `PostgreSQL` `Drizzle` `grammY` `zod`

### ⛓️ Solana dapps *(in progress)*
| Project | What | Stack |
|---|---|---|
| **Allien Mint** | NFT minting dapp, tested on devnet | `Rust` `Anchor` `Next.js` `Wallet Adapter` |
| **Sharbi Staking** | Token staking with on-chain rewards, typed-client pipeline (Anchor → IDL → Codama → `@solana/kit`) | `Rust` `Anchor` `Codama` `TypeScript` |

---

## 🛠️ Tech Stack

<div align="center">

![Python](https://skillicons.dev/icons?i=py,ts,rust,postgres,redis,fastapi,nextjs,react,tailwind,nodejs,docker,nginx,linux,githubactions,cloudflare&perline=8)

</div>

| | |
|---|---|
| **Languages** | Python · TypeScript · Rust · SQL |
| **Backend** | FastAPI · SQLAlchemy 2.0 (async) · Alembic · Pydantic v2 · Node.js · Drizzle · REST design · multi-tenant SaaS |
| **Frontend** | Next.js (App Router) · React · Tailwind · React Hook Form + zod · Radix UI · Framer Motion |
| **Blockchain** | Solana (Anchor, Codama, `@solana/kit`) · EVM (viem, log indexing, Uniswap V4, EIP-1967) |
| **Infra** | Ubuntu · systemd · Docker Compose · Nginx · Hetzner · Cloudflare · Backblaze B2 |
| **Testing** | pytest (async) · Playwright · Vitest · k6 |
| **Domain** | Double-entry accounting · IFRS · FBR e-invoicing · bank reconciliation · FIFO costing |

---

## 📊 Dashboard

<div align="center">

<!-- Cards rendered every 6 hours by .github/workflows/metrics.yml (scripts/stats.py), private repos included -->
<img src="./assets/stats/stats.svg" alt="GitHub activity" width="49%"/>
<img src="./assets/stats/languages.svg" alt="Most used languages" width="49%"/>
<img src="./assets/stats/calendar.svg" alt="Contribution calendar and streaks" width="99%"/>

</div>

---

<div align="center">

**Currently:** shipping Finanspiro features · maintaining Sentry Launch Bot · learning Solana/Anchor

<img src="./assets/footer.svg" width="100%" alt="footer"/>

</div>
