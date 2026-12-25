---
name: design
description: Use when building, restyling or cleaning up a dashboard, admin screen, SaaS UI or other data-heavy interface that needs precise, minimal design, or when a UI looks generic or sloppy and should look made for its product.
---

# Design Principles

**Core philosophy:** Every interface should look designed by a team that obsesses over 1-pixel differences. Not stripped, _crafted_. And designed for its specific context.

## Avoid AI Sameness

AI-generated UIs have a recognizable "median of the internet" feel. Polished but generic, like everything was designed by the same committee. Break out of that by making deliberate choices instead of reaching for defaults.

**AI default patterns to actively avoid:**

| AI default | Why it happens | Do this instead |
|---|---|---|
| Indigo/purple gradients | Tailwind's `bg-indigo-500` saturated training data | Choose an accent color that fits the product's emotional job |
| Inter or system fonts everywhere | Statistically safest choice | Pick typography that matches the product personality (see Choose Typography below) |
| Three-column icon grid | Every SaaS landing page template uses this | Vary card layouts by content type. Metric cards, feature cards, and testimonial cards should look different from each other |
| Centered hero + CTA button | The default starting point for every landing page | Consider what the user actually needs first. Maybe it's a dense dashboard, a split layout, or content-forward with no hero at all |
| Uniform border-radius on everything | `rounded-lg` applied without thinking | Pick a radius system and vary it by component role (sharp for data, softer for interactive) |
| White/light gray background + subtle shadow cards | The safest possible surface treatment | Commit to a depth strategy that matches the product (see Depth Strategy below) |
| Decorative gradients on hero sections | Looks "modern" without communicating anything | If using gradients, make them functional (show hierarchy, direct attention) not decorative |

**The test:** If you swapped your brand name with a competitor's and the design still works, it's too generic. Something about the color foundation, typography, spacing rhythm, or layout density should feel specific to _this_ product.

**Controlled imperfection creates character.** Perfect symmetry and uniform spacing everywhere reads as machine-generated. Human-designed interfaces have intentional asymmetry: a sidebar slightly narrower than expected, a headline that breaks the grid for emphasis, whitespace that breathes unevenly to create visual rhythm. These are deliberate choices, not sloppiness.

## Design Direction (REQUIRED)

**Before writing code, commit to a direction.** Don't default. Think about what this specific product needs to feel like.

### Think About Context

- **What does this product do?** A finance tool needs different energy than a creative tool.
- **Who uses it?** Power users want density. Occasional users want guidance.
- **What's the emotional job?** Trust? Efficiency? Delight? Focus?
- **What would make this memorable?** Every product has a chance to feel distinctive.

### Choose a Personality

| Direction | Feel | When to Use |
|---|---|---|
| Precision & Density | Tight spacing, monochrome, info-forward | Power users who live in the tool. Linear, Raycast, terminal aesthetics. |
| Warmth & Approachability | Generous spacing, soft shadows, friendly | Products that want to feel human. Notion, Coda, collaborative tools. |
| Sophistication & Trust | Cool tones, layered depth, gravitas | Products handling money or sensitive data. Stripe, Mercury. |
| Boldness & Clarity | High contrast, dramatic negative space | Modern, decisive products. Vercel, minimal dashboards. |
| Utility & Function | Muted palette, functional density | Work matters more than chrome. GitHub, developer tools. |
| Data & Analysis | Chart-optimized, technical but accessible | Analytics, metrics, business intelligence. |

Pick one. Or blend two. But commit to a direction that fits the product.

### Choose Foundation

**Color foundation** (don't default to warm):

- Warm (creams, warm grays): approachable, comfortable, human
- Cool (slate, blue-gray): professional, trustworthy, serious
- Pure neutrals (true grays): minimal, bold, technical
- Tinted (slight color cast): distinctive, memorable, branded

**Light or dark?** Dark feels technical, focused, premium. Light feels open, approachable, clean. Choose based on context.

**Accent color:** ONE that means something. Blue = trust. Green = growth. Orange = energy. Violet = creativity.

### Choose Layout

- **Dense grids** for information-heavy interfaces where users scan and compare
- **Generous spacing** for focused tasks where users need to concentrate
- **Sidebar nav** for multi-section apps with many destinations
- **Top nav** for simpler tools with fewer sections

### Choose Typography

- **System fonts**: fast, native, invisible (utility-focused products)
- **Neutral sans** (Geist, Inter): modern, clean, technical. Fine for dense tools, but a choice, not a default
- **Warmer sans** (Source Sans, Figtree): softer, more approachable
- **Monospace influence**: technical, developer-focused, data-heavy

## Core Craft (Non-Negotiable)

### The 4px Grid

All spacing uses 4px base: `4px` (micro), `8px` (tight), `12px` (standard), `16px` (comfortable), `24px` (generous), `32px` (major).

### Symmetrical Padding

Start with equal padding on all four sides, or one value for vertical and one for horizontal, such as `12px 16px`. Top and bottom match, and so do left and right. Break this only for a reason you can name, such as optical balance next to an icon.

### Border Radius

Pick one system and commit. Radii may leave the 4px grid:

- Sharp: 4px, 6px, 8px
- Soft: 8px, 12px
- Minimal: 2px, 4px, 6px

### Depth Strategy

**Match depth to design direction.** Different products need different approaches:

- **Borders-only (flat)**: Clean, technical. Linear, Raycast use almost no shadows.
- **Subtle single shadow**: Soft lift without complexity.
- **Layered shadows**: Rich, premium, dimensional. Stripe, Mercury.
- **Surface color shifts**: Background tints establish hierarchy without shadows.

**The craft is in the choice, not the complexity.** A flat interface with perfect spacing is more polished than shadow-heavy with sloppy details.

### Typography Hierarchy

- Headlines: 600 weight, -0.02em tracking
- Body: 400-500 weight
- Labels: 500 weight, positive tracking for uppercase
- Scale: 12px, 13px, 14px (base for dense tools), 16px (base for reading), 18px, 24px, 32px. Keep 11px for short labels, never for text someone has to read.

Use **monospace** for numbers, IDs, codes, timestamps. Use `tabular-nums` for columns.

**Font pairing:** Display font for headlines (one statement font) + neutral body font. Don't mix two display fonts.

### Color for Meaning Only

Gray builds structure. Color only appears when it communicates: status, action, error, success. Four-level contrast hierarchy: foreground → secondary → muted → faint.

## Card Layouts

**Internal layouts should vary by content.** A metric card doesn't have to look like a plan card doesn't have to look like a settings card. One might have a sparkline, another an avatar stack, another a progress ring.

**Surface treatment stays consistent:** same border weight, shadow depth, corner radius, padding scale.

## Isolated Controls

**Prefer native controls.** `<select>`, `<input type="date">` and `<dialog>` bring keyboard support, screen reader support and the mobile picker for free. Style the closed control and accept the native popup. Build a custom one only when the native control cannot do the job (search, multi-select, rich options), and then take it from an accessible library the project already uses. A hand-made select that ignores the arrow keys is a defect, however good it looks.

Custom select triggers: `display: inline-flex` with `white-space: nowrap` to keep text and icons on same row.

## Navigation Context

Screens need grounding:

- Navigation (sidebar or top)
- Location indicator (breadcrumbs, active state)
- User context (who's logged in)

When building sidebars, consider using same background as main content. Linear, Vercel use subtle border for separation rather than different backgrounds.

## Dark Mode

- **Borders over shadows**: Shadows less visible on dark backgrounds
- **Adjust semantic colors**: Desaturate for dark backgrounds
- **Same hierarchy, inverted values**

## Motion & Animation

**Motion is communication, not decoration.** Every animation should have a reason.

- **Timing:** 150-200ms for micro-interactions, 300-400ms for larger transitions
- **Easing:** `ease-out` for entrances, `ease-in` for exits, `ease-in-out` for state changes
- **Staggered reveals:** When loading multiple items, stagger by 50-75ms for polished feel
- **Scroll-triggered:** Subtle fade-in on scroll for long pages (opacity + small translateY)

Avoid: Spring physics, bouncy overshoots, parallax effects. Keep motion functional. Turn it off under `prefers-reduced-motion`.

## Texture & Atmosphere

For products that need visual depth beyond shadows:

- **Subtle gradients:** Background gradients (2-3% opacity shift) add dimension without distraction
- **Noise overlay:** 1-2% noise on large surfaces prevents flatness (especially dark mode)
- **Glass effects:** `backdrop-filter: blur()` for elevated surfaces, used sparingly
- **Border gradients:** Subtle gradient borders on hero cards for premium feel

Match to personality: Precision products stay flat. Sophisticated products layer depth.

## Anti-Patterns

Never:

- Dramatic drop shadows (`0 25px 50px...`)
- Large radius (16px+) on small elements
- Asymmetric padding without reason
- Focus outlines removed without a visible replacement
- Text below 4.5:1 contrast, muted and faint levels included
- Pure white cards on colored backgrounds
- Thick borders (2px+) for decoration
- Spring/bouncy animations
- Multiple accent colors
- Motion without purpose

## The Standard

Different products want different things. A dev tool wants precision and density. A collaborative product wants warmth and space. A financial product wants trust and sophistication.

**Same quality bar, context-driven execution.**

## Implementation

An existing product already has a direction. Read its tokens and two finished screens, and follow them over anything on this page.

Detect which styling approach the project uses, then apply the appropriate patterns. Before you write styles, read `references/craft-css.md` for plain CSS, CSS Modules or CSS-in-JS, or `references/craft-tailwind.md` for Tailwind:

- **CSS Modules / Vanilla CSS / styled-components**: Use semantic class names, CSS custom properties for theming, BEM-style naming for components
- **Tailwind CSS**: Use utility classes and extract components for reuse, not `@apply`
- **CSS-in-JS (Emotion, styled-components)**: Use component-based styling with theme support
- **No framework (vanilla)**: Use CSS custom properties for design tokens, semantic HTML, progressive enhancement

Then look at the rendered result at a phone and a desktop width, in light and dark if both exist. If you could not render it, say so.
