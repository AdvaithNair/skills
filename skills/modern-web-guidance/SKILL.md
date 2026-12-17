---
name: modern-web-guidance
description: "Look up offline Chrome Modern Web Guidance for HTML, CSS, DOM, forms, dialogs, popovers, accessibility, Core Web Vitals, and Baseline fallbacks."
---

# Modern web guidance

Look up modern HTML, CSS, and client-side browser JavaScript best practices from the bundled `guides/` corpus before reaching for ad-hoc workarounds or third-party dependencies. Exclude backend/server code and build tooling.

## Local-first workflow (zero network required)

The full Chrome Modern Web Guidance corpus is bundled in `guides/` by topic:
`accessibility`, `built-in-ai`, `css`, `forms`, `html`, `js`, `performance`, `privacy`, `pwa`, `security`, `ui-atoms`, `ui-behaviors`, `ui-components`, `user-experience`, `visual-design`, `wasm`, `webmcp`.

1. **Locate the matching guide(s) locally.** List the relevant category folder in `guides/<category>/` or search `guides/` with your file-search/grep tool using concrete platform nouns (`dialog`, `popover`, `anchor`, `container`, `autofill`, `select`, `scroll`, `lcp`, `passkey`, `sanitize`).
2. **Read both the specific use-case guide and any broader discipline guide** (for example, `guides/ui-components/dialog.md` + `guides/accessibility/accessibility.md` or `guides/forms/forms.md`).
3. **Apply the modern pattern with Baseline-aware fallbacks:**
   - **Baseline Widely Available:** safe to use without fallbacks.
   - **Not yet Widely Available:** follow the fallback recommendation in the guide unless the project defines a custom browser-support policy in `AGENTS.md`.
4. **Adapt vanilla HTML/CSS/JS cleanly to frameworks (React/Next.js/etc.):**
   - **Types:** preserve newly shipped HTML attributes (`popover`, `commandfor`, `interestfor`, `switch`) via narrow attribute casts instead of stripping the feature.
   - **SSR & bundlers:** guard `window`/`HTMLElement` during SSR; load polyfills dynamically inside client effects—never copy files out of `node_modules`.
   - **DOM, IDs & CSS:** call `showModal()`/`moveBefore()` via refs on non-VDOM-managed nodes, generate per-instance IDs/`anchor-name`s (`useId()`), and keep `:root` and `@starting-style` unscoped/top-level.

## Optional CLI legacy scan (when asked to modernize an entire web codebase)

Only when explicitly asked for a broad legacy-pattern scan across an existing codebase (and outbound network is permitted), you may run Chrome's CLI:

```sh
npx -y modern-web-guidance@latest legacy-scan <path> --json
```

Verify every finding against its `keepWhen` / `dropWhen` rubric, drop false positives (kept fallbacks, vendor code), and apply replacements using the corresponding local guide in `guides/`.

## Verify & summarize

Cross-check your implementation against the retrieved local guide(s) (modern API usage, accessibility, and required fallbacks), and mention in one concise line which Modern Web Guidance guide(s) shaped the change.
