# Warm Human-AI Visual Style — Token Reference

## Color tokens

| Role | Token | Hex |
|---|---|---|
| Canvas | `canvas` | `#F7F5F2` |
| Surface | `surface` | `#FFFFFF` |
| Warm surface | `surface-warm` | `#FFF8F1` |
| Text primary | `text-primary` | `#1E1E1E` |
| Text secondary | `text-secondary` | `#5A554F` |
| Text muted | `text-muted` | `#6D665F` |
| Border neutral | `border-neutral` | `#D8D2CB` |
| Connector neutral | `connector-neutral` | `#8A837C` |
| Human surface | `human-surface` | `#EEF5FA` |
| Human border | `human-border` | `#83A9C4` |
| Human emphasis | `human-emphasis` | `#2E5B7C` |
| Human icon | `human-icon` | `#6C98B6` |
| AI surface | `ai-surface` | `#FFF2E5` |
| AI border | `ai-border` | `#D88C4A` |
| AI emphasis | `ai-emphasis` | `#A85E22` |
| AI connector | `ai-connector` | `#C86D2A` |
| AI icon | `ai-icon` | `#F2B47D` |
| AI detail | `ai-detail` | `#8D4A18` |
| Evidence surface | `evidence-surface` | `#F4EFE9` |
| Evidence border | `evidence-border` | `#D7CCC1` |
| Dark summary | `summary-dark` | `#282522` |
| On dark | `on-dark` | `#FFFFFF` |
| On dark secondary | `on-dark-secondary` | `#E8E3DE` |
| On dark muted | `on-dark-muted` | `#BEB7B0` |

## Visual grammar

**Human = blue**
Intent, requirements, approval, review, governance, judgment, accountability.

**AI = orange**
Generation, execution, tool use, automation, iterative testing, agent loops, accelerated paths.

**Neutral = warm gray**
Shared context, dependencies, infrastructure, evidence, baseline process, non-agentic connectors.

## Recommended pairings

Human card:
- background `#EEF5FA`
- border `#83A9C4`
- label/emphasis `#2E5B7C`
- body text `#5A554F`

AI card:
- background `#FFF2E5`
- border `#D88C4A`
- label/emphasis `#A85E22`
- body text `#5A554F`

Evidence card:
- background `#F4EFE9`
- border `#D7CCC1`
- heading `#1E1E1E`
- body `#5A554F`

Main canvas:
- background `#F7F5F2`
- white or warm-white major panels
- avoid large saturated areas

## Geometry

- Major panel radius: 24–28 px
- Card radius: 14–18 px
- Badge radius: 10–12 px
- Standard border: 1.5–2 px
- Primary flow arrow: 3 px
- AI/accelerated arrow: 4 px
- Dashed connector: 2–2.5 px, dash 8 / gap 8

## Spacing

Use an 8 px rhythm:
`8, 16, 24, 32, 40, 48, 64`

Major panel padding:
`36–48 px`

Card padding:
`16–20 px`

## Intended character

The palette should feel:
- technical
- calm
- warm rather than clinical
- research/paper compatible
- suitable for Figma and presentations
- explicit about human accountability and AI acceleration

Avoid:
- neon orange
- strong purple gradients
- glossy 3D effects
- dark cyberpunk backgrounds by default
- using blue/orange without semantic meaning
