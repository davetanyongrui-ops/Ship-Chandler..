---
name: Maritime Industrial System
colors:
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#44474d'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#75777e'
  outline-variant: '#c5c6cd'
  surface-tint: '#515f78'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#0d1c32'
  on-primary-container: '#76849f'
  inverse-primary: '#b9c7e4'
  secondary: '#904d00'
  on-secondary: '#ffffff'
  secondary-container: '#ffa454'
  on-secondary-container: '#713b00'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#0d1c2e'
  on-tertiary-container: '#77859a'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d6e3ff'
  primary-fixed-dim: '#b9c7e4'
  on-primary-fixed: '#0d1c32'
  on-primary-fixed-variant: '#39475f'
  secondary-fixed: '#ffdcc3'
  secondary-fixed-dim: '#ffb77d'
  on-secondary-fixed: '#2f1500'
  on-secondary-fixed-variant: '#6e3900'
  tertiary-fixed: '#d5e3fc'
  tertiary-fixed-dim: '#b9c7df'
  on-tertiary-fixed: '#0d1c2e'
  on-tertiary-fixed-variant: '#3a485b'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  display-lg:
    fontFamily: Montserrat
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Montserrat
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg:
    fontFamily: Montserrat
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
  headline-md:
    fontFamily: Montserrat
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-caps:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '700'
    lineHeight: 16px
    letterSpacing: 0.05em
  mono-data:
    fontFamily: JetBrains Mono
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  base: 8px
  section-gap-desktop: 120px
  section-gap-mobile: 64px
  grid-margin: 24px
  grid-gutter: 24px
  container-max: 1280px
---

## Brand & Style

The design system is engineered to evoke a sense of absolute reliability, technical precision, and industrial strength. It caters to procurement officers, ship captains, and fleet managers who require efficiency and trust in high-stakes maritime environments.

The aesthetic follows a **Corporate / Modern** direction with **Industrial** undertones. It prioritizes clarity and structural integrity over decorative flair. The interface should feel like a high-end engineering tool: organized, robust, and dependable. Key visual drivers include heavy vertical rhythms, structured grids, and high-visibility indicators that mimic maritime safety standards.

**Visual Principles:**
- **Technical Precision:** Use alignment and consistent spacing to reflect engineering accuracy.
- **Industrial Scale:** Use large-scale imagery and bold headlines to mirror the physical scale of cargo ships and fabrication machinery.
- **Operational Clarity:** Eliminate visual noise to focus on logistical data and service capabilities.

## Colors

The palette is rooted in the "Midnight Navy" of the deep sea and the "Slate Grey" of heavy industry. 

- **Primary (Midnight Navy):** Used for headers, navigation, and primary branding. It communicates authority and depth.
- **Secondary (Safety Orange):** A high-visibility accent used exclusively for primary Calls to Action (CTAs), critical alerts, and status indicators. This mimics the safety equipment found on vessels.
- **Tertiary (Slate):** Used for secondary text, icons, and borders to provide a sophisticated, metallic feel.
- **Neutrals:** A range of cool greys and clean whites ensure the heavy primary colors don't overwhelm the user, maintaining high legibility for technical specifications.

## Typography

This design system utilizes a dual-sans-serif approach to balance impact with utility.

- **Headlines (Montserrat):** Chosen for its geometric stability and architectural feel. Large display titles should use heavy weights to command attention, mirroring the hull of a ship.
- **Body (Inter):** A workhorse font optimized for screen legibility. It handles dense logistical data and long-form service descriptions with ease.
- **Labels & Data:** Upper-case labels with increased letter spacing are used for categorizing services. For technical specifications or part numbers, a monospaced font (JetBrains Mono) is introduced to ensure character distinction.

## Layout & Spacing

The layout philosophy is a **Fixed Grid** system that transitions to fluid behavior on mobile devices. 

- **Desktop:** A 12-column grid with a maximum container width of 1280px. This creates an organized, "dashboard" feel for desktop users.
- **Spacing Rhythm:** Based on an 8px baseline. Large vertical gaps (120px) are used between major sections to allow the high-resolution industrial imagery to breathe.
- **Logistics Focus:** Use asymmetrical layouts for storytelling—e.g., a 7-column image of a vessel paired with 5 columns of technical text—to create a dynamic, editorial flow.
- **Mobile:** Elements stack vertically with a minimum 16px margin, ensuring touch targets for workers in the field are easily accessible.

## Elevation & Depth

To maintain a "technical tool" aesthetic, the design system avoids excessive shadows, opting instead for **Tonal Layers** and **Low-contrast Outlines**.

- **Surface Levels:** The primary background is white (Level 0). Cards and containers use a subtle Slate-50 tint (Level 1) to distinguish them from the page.
- **Depth:** Use thin 1px borders in Slate-200 rather than shadows. 
- **Interaction:** Only "Active" elements like primary buttons or hovered service cards receive a soft, medium-spread ambient shadow to indicate tangibility.
- **Overlays:** Modals and navigation menus use a heavy backdrop blur (12px) to maintain context while focusing on the foreground task.

## Shapes

The shape language is **Soft (0.25rem)**. 

While rounded corners improve scanability, the radius is kept minimal to retain the "hard" feel of fabricated steel and maritime containers. 
- **Buttons & Inputs:** 4px (0.25rem) radius.
- **Cards & Large Containers:** 8px (0.5rem) radius for a slightly more modern, approachable feel in service sections.
- **Icons:** Should be stroke-based (2px weight) with squared-off ends rather than rounded caps to match the industrial theme.

## Components

### Buttons
- **Primary:** Solid Midnight Navy with white text. High-contrast, sharp, and authoritative.
- **Action (CTA):** Solid Safety Orange. Used for "Request Quote" or "Emergency Supply."
- **Secondary:** Ghost style with a 1px Slate border.

### Cards
- **Service Cards:** Use a top-aligned industrial photo followed by a headline and brief description. Cards should have a subtle border but no shadow until hovered.
- **Inventory Cards:** Dense layouts featuring technical specs in the monospaced font.

### Form Fields
- **Inputs:** Large, clear input fields with 1px Slate borders. Labels are always visible above the field (never just placeholder text) to aid accuracy in data entry.
- **Status Badges:** Small pill-shaped chips used for logistics status (e.g., "In Transit", "Fabricating", "Docked") using a color-coded system (Blue/Orange/Grey).

### Special Components
- **Interactive Map:** A stylized vector map of the Singapore/Batam region with Midnight Navy water and Slate landmasses. Points of interest (Docks/Workshops) marked in Safety Orange.
- **Technical Specs Table:** A high-density data table with alternating row tints for readability, used for fabrication tolerances and chandlery catalogs.