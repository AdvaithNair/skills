---
name: security-audit
description: "Audit code or diffs for reachable security bugs (auth/authz, IDOR, injection, SSRF, fail-closed billing/capacity defaults, secret leaks)."
---

# Security audit

Audit a diff, module, or codebase for real, reachable security vulnerabilities. Never pad the report with generic OWASP boilerplate or theoretical risks without a concrete attack path.

## 1. Map trust boundaries first

Identify every untrusted input entry point (HTTP routes, server actions, RPCs, webhooks, CLI args, uploaded files, query params, env/config, stored external data) and every privileged sink (DB queries, file I/O, shell execution, outbound HTTP, HTML/DOM rendering, auth/session/billing state).

## 2. High-signal vulnerability classes to trace

1. **Authentication & authorization (including Server Actions & background jobs):**
   - Every mutation and sensitive read verifies *both* authentication and resource-level authorization (IDOR / cross-tenant leaks).
   - No trust in client-supplied user IDs, roles, prices, or flags.
2. **Fail-closed defaults & limits:**
   - Missing config, missing auth middleware, missing rate/capacity limit, or missing billing/entitlement data must **deny/error**—never fall back to permissive/unlimited access.
3. **Injection & unsafe deserialization:**
   - SQL/NoSQL injection, command/shell interpolation (`exec`/shell=True), path traversal (`../`), template/XSS/HTML sanitization gaps, prototype pollution.
4. **Outbound requests & webhooks (SSRF / forgery):**
   - User-controlled URLs validated against internal/metadata IPs and schemes; webhook signatures verified with constant-time comparison and replay protection.
5. **Secrets, tokens & logging:**
   - No hardcoded credentials, secrets leaked into client bundles/NEXT_PUBLIC env vars, or tokens/PII dumped into logs, error responses, or traces.
6. **Concurrency & state abuse:**
   - TOCTOU races on balance/quota/coupon/token redemption; idempotency gaps allowing double-spend or replay.

## 3. Prove reachability

For every candidate issue, trace the full path from untrusted input to sink (exact `file:line` chain) and, when safe locally, verify with a small repro or test. Drop anything blocked by an existing upstream guard you actually verified in code.

## Output

Order by exploitability and impact (`Critical`, `High`, `Medium`):
- **Location & attack path** (exact `file:line` entry → sink)
- **Concrete exploit scenario & impact**
- **Smallest root-cause fix** (plus the test or lint that locks it down)
- **Checked & cleared surfaces** (one-line list so the reader knows what was audited)
