# MENA market-entry compliance

The rules that get an app or a connected device **rejected, blocked or fined** in Saudi Arabia, the United Arab Emirates and Egypt. Every rule cites the regulator's own page, and the quote is copied from that page.

37 rules · 3 markets · 2 app stores · checked 2026-12-03 · [العربية](README.ar.md)

Most public compliance packs stop at the EU, the US and India. The Gulf and Egypt are where teams ship blind: a calling feature that needs a CST permit, a device without TDRA type approval, a privacy policy written for GDPR and used in a PDPL market, a listing with no Arabic metadata in a storefront whose default language is English (U.K.).

## What is inside

| Path | What it is |
| --- | --- |
| `rules/rules.json` | The single source of truth: 37 rules with English and Arabic text, severity, and the source page plus quote |
| `references/en/`, `references/ar/` | The rules as readable markdown, one file per market, generated from `rules.json` |
| `scripts/check.py` | A checker that reads a product profile and tells you which rules you have not covered |
| `scripts/build_site.py` | Regenerates the markdown and the bilingual site from `rules.json` |
| `examples/` | A sample app profile and a sample device profile |
| `docs/` | The GitHub Pages site (English and Arabic) |
| `SKILL.md` | The same pack written as an agent skill, for use inside an AI coding or research agent |

## Coverage

| Market | Regulators covered | Rules |
| --- | --- | --- |
| Saudi Arabia | CST, SASO, SDAIA, Ministry of Commerce | 10 |
| United Arab Emirates | TDRA, National Media Authority, UAE Data Office, Ministry of Economy | 9 |
| Egypt | NTRA, Personal Data Protection Centre, Consumer Protection Agency | 7 |
| Both app stores | Apple App Review, Google Play | 11 |

Themes: telecom device type approval and marking, voice/VoIP licensing, personal-data law (PDPL in all three countries), Arabic labelling and metadata, content rules, consumer and e-commerce duties, and store listing review.

## Quick start

Describe your product in a small JSON file. Everything you leave out is treated as not done.

```bash
cp examples/app-profile.example.json my-product.json
# edit my-product.json
python3 scripts/check.py --profile my-product.json
```

Output:

```
Wasal - 2026-12-03
37 rules: 16 pass, 7 fail, 6 manual, 8 n/a

FAIL   SA-03   blocker PSTN calling in Saudi Arabia needs a CST VVSP permit (SAR 15,000, 15 working days)
FAIL   AE-04   blocker VoIP over public networks in the UAE is limited to licensed operators and can be blocked
FAIL   EG-07   blocker product data is not in Arabic
...
```

Exit code is `1` when anything fails, so it drops into CI as a gate. `--json` gives machine-readable output. `--list-rules` prints every rule id.

The checker only confirms facts you wrote down. Anything that needs a human read of a regulator page comes back as `MANUAL` with the rule id, and you look the rule up in `references/`.

## Accuracy rules this pack follows

1. **A rule exists only if it was read on the regulator's site or PDF.** Quotes are copied, not paraphrased.
2. **Arabic sources keep Arabic quotes.** Where a law is Arabic and only a translation was readable, the rule says so and links both.
3. **Unverified rules are left out.** Not softened, not "probably". If you cannot find it here, it may still exist, but nobody guessed it for you.
4. **Dates are explicit.** `meta.checked` in `rules.json` is the day the sources were read. Re-check before a launch.

Known limits, in plain terms:

- The UAE PDPL is in force (Federal Decree-Law 45/2021), but its executive regulations were not published on the legislation portal when this pack was checked, so procedural deadlines are marked unconfirmed.
- Egypt's PDPL executive regulations (Ministerial Decree 816/2025) are recent. The official text is Arabic; the English quote in rule EG-04 and EG-05 comes from a published translation.
- Saudi and Egyptian registration schemes (SDAIA's National Register of Controllers, Egypt's Telephony handset system) are run by the regulator and can change without a new law.

This is a checklist, not legal advice.

## The site

`docs/` is a static site with the same content in English and Arabic. On GitHub Pages it serves at `https://<owner>.github.io/<repo>/`, with Arabic at `/ar/`.

## Rebuilding

```bash
python3 scripts/build_site.py
```

Edit `rules/rules.json`, then rebuild. Do not hand-edit `references/` or `docs/`.

## License

MIT. See `LICENSE`.
