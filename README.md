<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=200&color=0:0f172a,100:2563eb&text=Muhammad%20Farhan%20Bhatti&fontColor=ffffff&fontSize=44&fontAlignY=38&desc=Full-Stack%20%26%20Blockchain%20Developer&descAlignY=60&descSize=18" alt="header" width="100%"/>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=20&duration=3000&pause=1000&color=2563EB&center=true&vCenter=true&width=640&lines=Founder+%40+Finanspiro+%E2%80%94+live+SaaS+in+production;185k+lines+%C2%B7+67+tables+%C2%B7+2%2C800%2B+tests+%E2%80%94+built+solo;FastAPI+%C2%B7+Next.js+%C2%B7+PostgreSQL+%C2%B7+Solana+%C2%B7+EVM;Open+to+remote+roles+with+international+teams)](https://finanspiro.com)

[![Website](https://img.shields.io/badge/Finanspiro-finanspiro.com-2563eb?style=for-the-badge&logo=googlechrome&logoColor=white)](https://finanspiro.com)
[![Email](https://img.shields.io/badge/Email-bhatti.fani123%40gmail.com-0f172a?style=for-the-badge&logo=gmail&logoColor=white)](mailto:bhatti.fani123@gmail.com)
![Location](https://img.shields.io/badge/Islamabad-Pakistan-16a34a?style=for-the-badge&logo=googlemaps&logoColor=white)
![Status](https://img.shields.io/badge/Open%20to-Remote%20Work-f59e0b?style=for-the-badge)

</div>

---

## 👋 About

Software Engineering student (5th semester, COMSATS University Islamabad) and **solo full-stack developer who ships production software, not portfolio demos.**

I designed, built and operate **Finanspiro** alone, from database schema to servers. I also build blockchain tooling on EVM L2s and Solana/Anchor, and I work with an AI-assisted workflow (scoped prompt files, Claude Code, a maintained project-state reference) to move fast without losing architectural control.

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

<!-- Generated daily by .github/workflows/metrics.yml (includes private repo activity) -->
<img src="./github-metrics.svg" alt="GitHub metrics" width="100%"/>

</div>

---

<div align="center">

**Currently:** shipping Finanspiro features · maintaining Sentry Launch Bot · learning Solana/Anchor

<img src="https://capsule-render.vercel.app/api?type=waving&height=100&color=0:2563eb,100:0f172a&section=footer" width="100%" alt="footer"/>

</div>
