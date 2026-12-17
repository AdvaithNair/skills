---
name: ui-craft
description: "Design or build user interfaces with clear product hierarchy, visual craft, complete loading/empty/error states, and real-browser screenshot proof."
---

# UI craft

Build user interfaces with deliberate product focus, crisp visual hierarchy, complete interaction states, and real-browser visual proof.

## 1. Anchor to the user's primary decision

Read the project's product brief or design system first. Before laying out components:
1. Name the **single primary decision or action** the user comes to this screen for, plus what happens right before and after it.
2. Put the primary answer where the eye lands first; move secondary metadata, settings, and edge actions into progressive disclosure.
3. Choose a useful default; add a toggle or configuration control only when users genuinely need different outcomes.
4. Explain each major layout choice in one line tied to a ranked user goal.

## 2. Visual craft & anti-slop discipline

- **Respect the existing design system first.** Match existing tokens, spacing scale, typography, and component primitives. For greenfield work, establish one cohesive palette, type scale, and spacing rhythm before building screens.
- **Avoid generic AI UI slop:** no gratuitous purple-to-blue gradients, no identical stacked glass/shadow cards wrapping every piece of text, no decorative icons/badges that carry no information, no walls of equal-weight KPI boxes.
- **Hierarchy through restraint:** use typography scale, weight, alignment, whitespace, and contrast—not extra borders and nested containers—to separate sections.
- **Native web platform first:** consult [modern-web-guidance](../modern-web-guidance/SKILL.md) for dialogs, popovers, forms, anchor positioning, container queries, and CSS transitions before pulling in heavy JS libraries.

## 3. Complete every real state

Never ship happy-path-only UI. Explicitly design and verify:
- **Loading / skeleton** state (no jarring layout shifts / CLS).
- **Empty** state (clear explanation + direct next action).
- **Error / offline** state (plain-English recovery path, never a silent spinner or raw stack trace).
- **Keyboard, focus, and responsive** behavior (desktop + narrow/mobile viewport).

## 4. Verify in a real browser (mandatory)

"It compiles" or reading JSX is never UI proof.
- Render the actual page in a real browser (using a project `verify-<app>` skill, Playwright, or browser preview tools).
- Walk through the flow as a first-time user to spot the first confusing or misaligned step, inspect real screenshots across viewports and states, and fix visual issues directly.
- When migrating an existing component for **visual parity**, capture baseline screenshots *before* editing and verify via pixel/visual diff—never modify the baseline to force a pass.
- Run [web-design-guidelines](../web-design-guidelines/SKILL.md) for a final accessibility and interaction audit before shipping.
