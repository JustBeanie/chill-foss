# chill-foss brand

The mascot is **Mellow**, a capybara: the internet's most famously relaxed animal. Mellow sits half in the water, eyes closed, with a small leaf sprouting on its head. Nothing about Mellow should ever look stressed.

## Mellow

- **Personality:** unbothered, kind, dry sense of humor. Never mocks people, only sighs at drama.
- **Says things like:** "Small PRs, please." "Bring sources, not stress." "Nothing here. Mellow is pleased."
- **Never:** angry, shouting, holding a sign, or wearing anything political. Mellow has no opinions on anything except baths and diff size.
- **Pronouns:** it/its, or just "Mellow".

## Files

| File | Use |
|---|---|
| `brand/logo.svg` | Mellow, the logo mark. Hand-drawn; edit this file directly |
| `brand/logo-512.png` | Mellow as a 512px PNG for avatars and social previews |
| `brand/banner.svg` | README header. Generated |
| `brand/chill-button.svg` | "Keep it chill" button, shaped like the Buy Me a Coffee button. Use it at `width="180"` next to a coffee button, linking to `CHILL.md`. Generated |
| `badges/*.svg` | Tag badges and adopter badges. Generated |

Run `python tools/make_brand.py` after changing the logo, a color, or a badge label.

## Palette

| Name | Hex | Used for |
|---|---|---|
| Moss | `#2F4A3A` | Text, badge label side |
| Sage | `#6B8F71` | Primary accent, ring, "chill" and "low" badges |
| Cream | `#F4EFE6` | Backgrounds |
| Water | `#9CC5C9` | Water line, soft accents |
| Capybara | `#A9774D` / `#8A5C38` | Mascot fur |

Stress flags use muted, warm colors instead of alarm red: terracotta `#C0634A` (AI banned), amber `#D9A441` (state funded), mauve `#8E6C8A` (politics), wine `#8B3A52` (hostile maintainers), charcoal `#2B2B2B` (high cortisol).

## Badges for your project

Badges are pills with a moss label side and a small leaf mark. Two are meant for other projects:

- `badges/low-cortisol.svg`: your project passes the [Low-Cortisol Project Standard](../CHILL.md) self-check
- `badges/chill-listed.svg`: your project is listed in chill-foss

Copy the SVG into your own repo and link it, rather than hotlinking, so it always loads.

## Voice

Relaxed, dry, a little funny. The jokes go in headings and intros. Entries and evidence stay plain and factual.

## License

CC0, like the rest of the repo.
