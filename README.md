# FinFlow AI

Autonomous procurement intelligence, policy compliance (`P01`–`P10`), and document verification platform powered by **React + TypeScript + Vite**, **Supabase** (Postgres + Edge Functions), and **Vercel**.

- **Live Web App (Vercel):** https://finflow-ai-nine.vercel.app
- **Supabase Project (`finflow.ai`):** https://supabase.com/dashboard/project/nziydmazgkmsytsirdyn

---

## Core Capabilities

- **AI Intelligence Centre (`P01`–`P10` + Document Verification)**
  - Evaluates purchase requests against all 10 corporate finance policies (`P01`–`P10`): approval matrix, competitive quotes, approved vendor registry, department budget guardrails, purchase splitting detection (7-day window), duplicate detection, leave & delegation, separation of duties, human authorization, and immutable audit logging.
  - Verifies vendor compliance documents (`GST Certificate`, `PAN`, `Bank Proof`, `IT Security Review`) from Supabase `vendor_documents` and validates uploaded/pasted **GSTIN**, **PAN**, **IFSC**, quote counts, and document-vs-request amount cross-checks.
- **Role-Based Portals**
  - **Admin Portal:** Executive Overview, Purchase Requests, AI Intelligence Centre, Approval Workflows, Budget Intelligence, Vendor Management, Procurement Ledger, Policy Compliance, Workflow Analytics, Audit Trail, Employee Management, and Settings.
  - **Employee Portal:** Submit purchase requests, track approvals, and upload supporting documents.
  - **Vendor Portal:** Respond to Purchase Orders, submit invoices, upload compliance documents, and raise support tickets.
- **Full-Stack Persistence (Supabase)**
  - Custom user registration & login backed by `public.app_accounts` (`pgcrypto` bcrypt hashing).
  - Live Postgres tables (`employees`, `department_budgets`, `vendors`, `vendor_documents`, `policies`, `purchase_requests`, `audit_events`, `app_workspace_state`) served via the `finflow-api` Supabase Edge Function.

---

## Python Finance Engine (`finance_engine/`)

- `finance_engine/finance_rules.py`: Deterministic checks for policies `P01`–`P10`.
- `finance_engine/policy_engine.py`: Orchestrator (`run_policy_engine`).
- `finance_engine/main.py`: Sample runner.

---

## Demo Accounts (or Create Your Own Account)

You can register any new account directly on the **Create Account** tab, or use these seeded demo credentials:

| Role | Email | Password |
| :--- | :--- | :--- |
| **Admin** | `elena.vance@finflow.ai` | `FinFlow2026!` |
| **Employee** | `marcus.chen@finflow.ai` | `Employee2026!` |
| **Vendor** | `billing@snowflake-demo.com` | `Vendor2026!` |
