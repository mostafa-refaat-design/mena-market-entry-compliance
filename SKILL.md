---
name: mena-market-entry-compliance
description: Check whether an app, connected device or online store can legally launch in Saudi Arabia, the UAE or Egypt. Use when a task touches Gulf or Egyptian market entry, telecom device approval, VoIP or calling features, PDPL/privacy, Arabic labelling or metadata, content rules, consumer law, or App Store and Google Play review for these markets. Every rule cites the regulator page it came from.
license: MIT
version: 1.0.0
---

# MENA market-entry compliance

Use this skill before shipping to Saudi Arabia (SA), the United Arab Emirates (AE) or Egypt (EG), and when reviewing a listing, a privacy policy or a device plan for those markets.

## When to use it

- A product, app or device is about to be released in SA, AE or EG.
- The product has a calling or VoIP feature, user accounts, personal data, user content, or in-app purchases.
- A device has a radio, a SIM, or ships as consumer hardware.
- Someone asks what Arabic text, labels or store metadata these markets require.
- An app store listing is being localised for Arabic.

## How to run it

1. **Describe the product.** Copy `examples/app-profile.example.json` or `examples/device-profile.example.json` and fill it in. Missing keys count as "not done".
2. **Run the checker.**
   ```bash
   python3 scripts/check.py --profile my-product.json
   ```
   `FAIL` is a rule you have not met. `MANUAL` is a rule the script cannot verify: open `references/en/<market>.md` at that rule id and read the requirement plus the regulator quote.
3. **Answer every MANUAL.** For content rules, device customs, ad disclosures and the National Register question, the answer is a sentence in the plan, not a code change.
4. **Cite in your output.** When you report a blocker, quote the rule id and the regulator page from `rules/rules.json`. Do not restate a rule from memory.

## Rule map

| Prefix | Market | Regulator sources |
| --- | --- | --- |
| SA | Saudi Arabia | CST (device licensing, VVSP permit), SASO (Arabic marking), SDAIA (PDPL), Ministry of Commerce (e-commerce) |
| AE | UAE | TDRA (type approval, VoIP policy, internet access), National Media Authority, UAE Data Office (PDPL), Ministry of Economy |
| EG | Egypt | NTRA (type approval), Telephony handset registration, Data Protection Centre (PDPL regulations), Consumer Protection Law |
| ALL | Both stores | Apple App Review Guidelines, App Store Connect localisation, Google Play Data safety and Metadata policies |

## Judgment calls this skill already made for you

- **Calling over the public phone network is a licensed service in SA and AE.** In Saudi Arabia it needs a CST VVSP permit; in the UAE only licensed operators may provide it and a licensee can block unlicensed VoIP. An in-app voice call to another user of the same app is a different question from calling a phone number; the rules here cover the PSTN case, which is the one regulators enforce.
- **Arabic is not optional for device labels and consumer product data.** Saudi SASO and Egyptian consumer law both require Arabic, with other languages allowed alongside. For app store metadata, Arabic is supported but the SAU, ARE and EGY storefronts default to English (U.K.), so an app with no Arabic localisation shows English text to those users.
- **A GDPR privacy policy is not a PDPL policy.** All three countries have their own law, and Egypt's regulations add a licence or permit from the Data Protection Centre.
- **Content rules are enforced at the network, not the store.** TDRA's prohibited categories apply whatever the app store listing says.

## Guardrails

- Do not invent a requirement. If it is not in `rules/rules.json`, say it is not covered rather than guessing.
- Do not present a rule as current without checking `meta.checked` and, for a live launch, the cited page.
- Keep the source URL with every claim you pass on. The value of this pack is that the citation travels with the rule.
- This is a compliance checklist, not legal advice. Say so when the stakes are high.
