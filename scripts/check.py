#!/usr/bin/env python3
"""Check a product profile against the MENA market-entry rules in this pack.

    python3 scripts/check.py --profile examples/app-profile.example.json
    python3 scripts/check.py --profile my-product.json --json
    python3 scripts/check.py --list-rules

The checker is deliberately mechanical: it can only confirm facts you have written
down in the profile. Anything that needs a human read of a regulator page comes back
as MANUAL, with the rule id to look up in references/.

Exit codes: 0 = no blockers, 1 = at least one FAIL, 2 = bad input.
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES_PATH = os.path.join(ROOT, "rules", "rules.json")

PASS, FAIL, MANUAL, NA = "PASS", "FAIL", "MANUAL", "N/A"


def get(profile, path, default=None):
    cur = profile
    for key in path.split("."):
        if not isinstance(cur, dict) or key not in cur:
            return default
        cur = cur[key]
    return cur


def markets(profile):
    return get(profile, "product.markets", []) or []


def kind(profile):
    return get(profile, "product.kind", "app")


def is_device(profile):
    return kind(profile) in ("device", "both")


def feature(profile, name):
    return bool(get(profile, "product.features." + name, False))


def localizations(profile, store):
    return [str(x).lower() for x in (get(profile, "stores.%s.localizations" % store, []) or [])]


def need(profile, path, rule_hint=""):
    return bool(get(profile, path, False))


def check_sa_01(p):
    if not is_device(p) or "SA" not in markets(p):
        return NA, "no device shipped to Saudi Arabia"
    if need(p, "devices.type_approval.SA"):
        return PASS, "CST type approval recorded"
    return FAIL, "no CST equipment licence / certificate of conformity for Saudi Arabia"


def check_sa_02(p):
    if not is_device(p) or "SA" not in markets(p):
        return NA, "no device shipped to Saudi Arabia"
    if need(p, "devices.arabic_label"):
        return PASS, "Arabic marking data on the product"
    return FAIL, "product marking is not in Arabic"


def check_sa_03(p):
    if not feature(p, "voip_pstn") or "SA" not in markets(p):
        return NA, "no PSTN calling feature in Saudi Arabia"
    if need(p, "services.vvsp_permit"):
        return PASS, "VVSP permit recorded"
    return FAIL, "PSTN calling in Saudi Arabia needs a CST VVSP permit (SAR 15,000, 15 working days)"


def check_sa_04(p):
    if "SA" not in markets(p):
        return NA, "Saudi Arabia not targeted"
    if need(p, "privacy.consent_flow") and need(p, "privacy.consent_withdrawal"):
        return PASS, "consent collected and withdrawable"
    return FAIL, "consent flow or consent withdrawal missing"


def check_sa_05(p):
    if "SA" not in markets(p):
        return NA, "Saudi Arabia not targeted"
    return (PASS, "breach process recorded") if need(p, "privacy.breach_process") else (FAIL, "no 72-hour breach notification process")


def check_sa_06(p):
    if "SA" not in markets(p):
        return NA, "Saudi Arabia not targeted"
    ok = need(p, "privacy.records_of_processing")
    if feature(p, "health_data") or need(p, "privacy.sensitive_data"):
        ok = ok and need(p, "privacy.dpo_appointed") and need(p, "privacy.impact_assessment")
    return (PASS, "records of processing in place") if ok else (FAIL, "records of processing, DPO or impact assessment missing")


def check_sa_07(p):
    if "SA" not in markets(p):
        return NA, "Saudi Arabia not targeted"
    return MANUAL, "confirm whether your activity must register in SDAIA's National Register of Controllers"


def check_sa_08(p):
    if not feature(p, "direct_marketing") or "SA" not in markets(p):
        return NA, "no direct marketing in Saudi Arabia"
    return (PASS, "marketing opt-out recorded") if need(p, "privacy.marketing_optout") else (FAIL, "direct marketing needs consent plus an easy stop mechanism")


def check_sa_09(p):
    if not need(p, "commerce.sells_goods") or "SA" not in markets(p):
        return NA, "no goods sold in Saudi Arabia"
    return (PASS, "Commercial Register entry recorded") if need(p, "commerce.commercial_register.SA") else (FAIL, "e-shop is not registered in the Saudi Commercial Register")


def check_sa_10(p):
    if not need(p, "commerce.sells_goods") or "SA" not in markets(p):
        return NA, "no goods sold in Saudi Arabia"
    return MANUAL, "check ad disclosures: product name, seller name and contact, no misleading claims"


def check_ae_01(p):
    if not is_device(p) or "AE" not in markets(p):
        return NA, "no device shipped to the UAE"
    return (PASS, "TDRA type approval recorded") if need(p, "devices.type_approval.AE") else (FAIL, "no TDRA registration and type approval")


def check_ae_02(p):
    if not is_device(p) or "AE" not in markets(p):
        return NA, "no device shipped to the UAE"
    return (PASS, "TAR conformity mark recorded") if need(p, "devices.tar_mark") else (FAIL, "TAR conformity mark missing on the equipment")


def check_ae_03(p):
    if not is_device(p) or "AE" not in markets(p):
        return NA, "no device shipped to the UAE"
    return MANUAL, "confirm TDRA customs clearance permission with your importer before shipping"


def check_ae_04(p):
    if not feature(p, "voip_pstn") or "AE" not in markets(p):
        return NA, "no PSTN calling feature in the UAE"
    if need(p, "services.voip_licence.AE"):
        return PASS, "licensed operator arrangement recorded"
    return FAIL, "VoIP over public networks in the UAE is limited to licensed operators and can be blocked"


def check_ae_05(p):
    if "AE" not in markets(p):
        return NA, "UAE not targeted"
    return MANUAL, "review content against TDRA prohibited categories (adult, gambling, drugs, terror and related)"


def check_ae_06(p):
    if "AE" not in markets(p):
        return NA, "UAE not targeted"
    return MANUAL, "review published content and ads against the UAE Media Content Standards"


def check_ae_07(p):
    if "AE" not in markets(p):
        return NA, "UAE not targeted"
    return (PASS, "consent and withdrawal recorded") if need(p, "privacy.consent_flow") else (FAIL, "PDPL requires consent before processing, with an easy withdrawal")


def check_ae_08(p):
    if "AE" not in markets(p):
        return NA, "UAE not targeted"
    ok = need(p, "privacy.breach_process") and need(p, "privacy.records_of_processing")
    return (PASS, "breach process and records recorded") if ok else (FAIL, "breach reporting or processing records missing")


def check_ae_09(p):
    if not need(p, "commerce.sells_goods") or "AE" not in markets(p):
        return NA, "no goods sold in the UAE"
    ok = need(p, "commerce.invoice") and need(p, "commerce.returns_policy")
    return (PASS, "invoice and returns policy recorded") if ok else (FAIL, "digital merchant invoice or returns policy missing")


def check_eg_01(p):
    if not is_device(p) or "EG" not in markets(p):
        return NA, "no device shipped to Egypt"
    return (PASS, "NTRA type approval recorded") if need(p, "devices.type_approval.EG") else (FAIL, "no NTRA type approval for the model")


def check_eg_02(p):
    if not is_device(p) or "EG" not in markets(p):
        return NA, "no device shipped to Egypt"
    return (PASS, "Arabic user manual recorded") if need(p, "devices.arabic_manual") else (FAIL, "Arabic user manual missing from the type-approval file")


def check_eg_03(p):
    if not is_device(p) or "EG" not in markets(p):
        return NA, "no device shipped to Egypt"
    return (PASS, "handset registration recorded") if need(p, "devices.imei_registered") else (FAIL, "mobile phones must be registered in the Telephony system to stay working")


def check_eg_04(p):
    if "EG" not in markets(p):
        return NA, "Egypt not targeted"
    return (PASS, "controller licence recorded") if need(p, "privacy.controller_licence.EG") else (FAIL, "no licence or permit from Egypt's Data Protection Centre")


def check_eg_05(p):
    if "EG" not in markets(p):
        return NA, "Egypt not targeted"
    ok = need(p, "privacy.consent_records") and need(p, "privacy.retention_policy")
    return (PASS, "consent register and retention recorded") if ok else (FAIL, "consent register or retention and erasure missing")


def check_eg_06(p):
    if "EG" not in markets(p):
        return NA, "Egypt not targeted"
    if get(p, "product.entity_countries", []) and "EG" in (get(p, "product.entity_countries", []) or []):
        return NA, "local entity in Egypt"
    return (PASS, "local representative recorded") if need(p, "privacy.local_representative.EG") else (FAIL, "foreign controller needs a representative in Egypt")


def check_eg_07(p):
    if "EG" not in markets(p) or not (need(p, "commerce.sells_goods") or is_device(p)):
        return NA, "no product data published in Egypt"
    return (PASS, "Arabic product data recorded") if need(p, "commerce.arabic_product_data") else (FAIL, "product data is not in Arabic")


def title_check(store):
    def fn(p):
        title = get(p, "stores.%s.title" % store, "")
        if not title:
            return MANUAL, "no store title in the profile"
        problems = []
        if len(title) > 30:
            problems.append("%d characters" % len(title))
        if any(ch in title for ch in "!?#$%*"):
            problems.append("special characters")
        return (FAIL, ", ".join(problems)) if problems else (PASS, "title within limits")
    return fn


def check_all_01(p):
    return MANUAL, "legal compliance is the publisher's responsibility in every market listed"


def check_all_02(p):
    ok = need(p, "privacy.consent_flow") and need(p, "privacy.consent_withdrawal")
    return (PASS, "consent and withdrawal recorded") if ok else (FAIL, "consent or withdrawal missing for store review")


def check_all_03(p):
    if not feature(p, "user_generated_content"):
        return NA, "no user-generated content"
    return (PASS, "UGC moderation recorded") if need(p, "stores.apple.ugc_moderation") else (FAIL, "UGC app needs filtering, reporting, blocking and contact info")


def check_all_05(p):
    return (PASS, "age rating answered") if need(p, "stores.apple.age_rating_answered") else (FAIL, "age rating questions not answered")


def check_all_06(p):
    if not feature(p, "in_app_payments"):
        return NA, "no digital purchases"
    return (PASS, "in-app purchase recorded") if need(p, "stores.apple.iap_used") else (FAIL, "digital unlocks must use in-app purchase")


def check_all_07(p):
    if not feature(p, "accounts"):
        return NA, "no accounts"
    return (PASS, "in-app account deletion recorded") if need(p, "stores.apple.account_deletion") else (FAIL, "account creation without in-app account deletion")


def check_all_08(p):
    if "ar" in localizations(p, "apple"):
        return PASS, "Arabic localization present"
    return FAIL, "no Arabic App Store localization; these storefronts default to English (U.K.)"


def check_all_09(p):
    if not get(p, "stores.google.listed", False):
        return NA, "not on Google Play"
    return (PASS, "Data safety declared") if need(p, "stores.google.data_safety_completed") else (FAIL, "Data safety form not completed")


def check_all_11(p):
    return MANUAL, "Play adds no extra gate for these markets; the regulator rules above still apply"


CHECKS = {
    "SA-01": check_sa_01, "SA-02": check_sa_02, "SA-03": check_sa_03, "SA-04": check_sa_04,
    "SA-05": check_sa_05, "SA-06": check_sa_06, "SA-07": check_sa_07, "SA-08": check_sa_08,
    "SA-09": check_sa_09, "SA-10": check_sa_10,
    "AE-01": check_ae_01, "AE-02": check_ae_02, "AE-03": check_ae_03, "AE-04": check_ae_04,
    "AE-05": check_ae_05, "AE-06": check_ae_06, "AE-07": check_ae_07, "AE-08": check_ae_08,
    "AE-09": check_ae_09,
    "EG-01": check_eg_01, "EG-02": check_eg_02, "EG-03": check_eg_03, "EG-04": check_eg_04,
    "EG-05": check_eg_05, "EG-06": check_eg_06, "EG-07": check_eg_07,
    "ALL-01": check_all_01, "ALL-02": check_all_02, "ALL-03": check_all_03,
    "ALL-04": title_check("apple"), "ALL-05": check_all_05, "ALL-06": check_all_06,
    "ALL-07": check_all_07, "ALL-08": check_all_08, "ALL-09": check_all_09,
    "ALL-10": title_check("google"), "ALL-11": check_all_11,
}


def main():
    ap = argparse.ArgumentParser(description="Check a product profile against the MENA market-entry rules.")
    ap.add_argument("--profile", help="path to a product profile JSON file")
    ap.add_argument("--rules", default=RULES_PATH, help="path to rules.json")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of a table")
    ap.add_argument("--list-rules", action="store_true", help="list rule ids and titles, then exit")
    args = ap.parse_args()

    try:
        data = json.load(open(args.rules, encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print("cannot read rules file: %s" % exc, file=sys.stderr)
        return 2
    rules = data["rules"]

    if args.list_rules:
        for r in rules:
            print("%-7s %-6s %-10s %s" % (r["id"], r["market"], r["severity"], r["title_en"]))
        return 0

    if not args.profile:
        ap.error("--profile is required unless --list-rules is used")
    try:
        profile = json.load(open(args.profile, encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print("cannot read profile: %s" % exc, file=sys.stderr)
        return 2

    results = []
    for r in rules:
        fn = CHECKS.get(r["id"])
        status, msg = fn(profile) if fn else (MANUAL, "no automated check")
        results.append({"id": r["id"], "market": r["market"], "severity": r["severity"],
                        "title": r["title_en"], "status": status, "message": msg,
                        "source": r["source"]["url"]})

    counts = {k: sum(1 for x in results if x["status"] == k) for k in (PASS, FAIL, MANUAL, NA)}

    if args.json:
        json.dump({"product": get(profile, "product.name", ""), "counts": counts, "results": results},
                  sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        name = get(profile, "product.name", "unnamed product")
        print("%s - %s" % (name, data["meta"]["checked"]))
        print("%d rules: %d pass, %d fail, %d manual, %d n/a"
              % (len(results), counts[PASS], counts[FAIL], counts[MANUAL], counts[NA]))
        print()
        for x in results:
            if x["status"] == NA:
                continue
            print("%-6s %-7s %-6s %s" % (x["status"], x["id"], x["severity"], x["message"]))
        fails = [x for x in results if x["status"] == FAIL]
        if fails:
            print()
            print("Blocked by %d rule(s). Read references/en/ for the citation and the official page:" % len(fails))
            for x in fails:
                print("  %s  %s" % (x["id"], x["source"]))

    return 1 if counts[FAIL] else 0


if __name__ == "__main__":
    sys.exit(main())
