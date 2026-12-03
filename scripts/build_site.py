#!/usr/bin/env python3
"""Build the reference markdown and the bilingual GitHub Pages site from rules/rules.json.

Usage: python3 scripts/build_site.py
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKET_ORDER = ["SA", "AE", "EG", "ALL"]
AREA_ORDER = ["devices", "services", "data", "content", "commerce", "stores", "localization"]

T = {
    "en": {
        "site_title": "MENA market-entry compliance",
        "tagline": "The rules that get an app or a connected device rejected, blocked or fined in Saudi Arabia, the UAE and Egypt. Each rule cites the regulator's own page.",
        "lang_switch": "العربية",
        "lang_href": "ar/index.html",
        "what": "What this is",
        "what_p1": "A pack for people shipping a product into Saudi Arabia, the United Arab Emirates and Egypt. It lists the entry rules that actually stop a launch: telecom device approval, voice licensing, personal-data law, Arabic labelling, content rules, consumer law, and the two app stores' review requirements.",
        "what_p2": "Every rule carries the regulator's own wording and a link to the page it came from. Rules we could not read on an official source were left out rather than guessed.",
        "what_p3": "It is not legal advice. It is a checklist that tells you which question to ask and where the answer lives.",
        "stats": "rules",
        "markets": "markets",
        "stores": "app stores",
        "checked": "last checked",
        "rules_head": "The rules",
        "source": "Source",
        "quote": "From the source",
        "note": "Note",
        "checker": "Run the checker",
        "checker_p": "The pack ships a script that reads a small JSON description of your product and flags the rules you have not covered. It only checks what can be checked mechanically; everything else comes back as MANUAL.",
        "checker_usage": "python3 scripts/check.py --profile examples/app-profile.example.json",
        "method": "How the sources were checked",
        "method_p": "Each rule was opened on the regulator's site or PDF and read there. Quotes are copied, not paraphrased. Where the source is Arabic, the quote is Arabic. Where a law is published in Arabic and only a translation was readable, the rule says so.",
        "limits": "Known limits",
        "limits_p": "Regulators revise these rules. The UAE PDPL executive regulations were not published on the legislation portal when this pack was checked, so procedural deadlines there are marked as unconfirmed. Saudi and Egyptian registration rules are issued by the regulator and can change without a new law. Re-check the cited page before you rely on a rule for a launch.",
        "footer": "MIT licensed. Built for the MENA gap: no other public pack covers these three regulators.",
    },
    "ar": {
        "site_title": "الامتثال لدخول أسواق الشرق الأوسط",
        "tagline": "القواعد التي تُرفض أو تُحجب أو تُغرَّم بسببها التطبيقات والأجهزة المتصلة في السعودية والإمارات ومصر، وكل قاعدة مسندة إلى صفحة الجهة التنظيمية نفسها.",
        "lang_switch": "English",
        "lang_href": "../index.html",
        "what": "ما هذه الحزمة",
        "what_p1": "حزمة لمن يطلق منتجًا في السعودية والإمارات ومصر. تجمع قواعد الدخول التي توقف الإطلاق فعلًا: اعتماد أجهزة الاتصالات، وترخيص الخدمات الصوتية، وقانون البيانات الشخصية، والبيانات بالعربية، وقواعد المحتوى، وقانون المستهلك، ومتطلبات مراجعة المتجرين.",
        "what_p2": "كل قاعدة تحمل نص الجهة التنظيمية ورابط الصفحة التي أُخذت منها. وما لم نتمكن من قراءته على مصدر رسمي تُرك خارج الحزمة بدلًا من تخمينه.",
        "what_p3": "هذه ليست استشارة قانونية، بل قائمة تحقق تخبرك أي سؤال تسأل وأين تجد جوابه.",
        "stats": "قاعدة",
        "markets": "أسواق",
        "stores": "متجرَي تطبيقات",
        "checked": "آخر تحقق",
        "rules_head": "القواعد",
        "source": "المصدر",
        "quote": "من المصدر",
        "note": "ملاحظة",
        "checker": "تشغيل أداة الفحص",
        "checker_p": "تضم الحزمة سكربتًا يقرأ وصفًا مختصرًا بصيغة JSON لمنتجك ويكشف القواعد غير المغطاة. يفحص ما يمكن فحصه آليًا فقط، وما تبقى يظهر بحالة MANUAL.",
        "checker_usage": "python3 scripts/check.py --profile examples/app-profile.example.json",
        "method": "كيف تحققنا من المصادر",
        "method_p": "كل قاعدة فُتحت على موقع الجهة التنظيمية أو ملفها وقُرئت هناك. والاقتباسات منقولة لا معاد صياغتها. وحين يكون المصدر عربيًا يكون الاقتباس عربيًا، وحين يكون القانون عربيًا ولم تتوفر إلا ترجمة، تذكر القاعدة ذلك.",
        "limits": "حدود معروفة",
        "limits_p": "الجهات التنظيمية تحدّث هذه القواعد. اللائحة التنفيذية لقانون حماية البيانات الإماراتي لم تكن منشورة على بوابة التشريعات عند التحقق، لذا مواعيدها الإجرائية موسومة بأنها غير مؤكدة. وقواعد التسجيل في السعودية ومصر تصدرها الجهة التنظيمية وقد تتغير دون قانون جديد. أعد التحقق من الصفحة المذكورة قبل الاعتماد على قاعدة في إطلاق منتج.",
        "footer": "برخصة MIT. صُنعت لسد فراغ الشرق الأوسط: لا توجد حزمة عامة أخرى تغطي هذه الجهات الثلاث.",
    },
}

SEV = {
    "blocker": {"en": "Blocker", "ar": "مانع"},
    "risk": {"en": "Risk", "ar": "خطر"},
    "advisory": {"en": "Advisory", "ar": "إرشادي"},
}


def esc(s):
    return html.escape(s or "", quote=True)


CODE_RUN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._/:-]*[0-9][A-Za-z0-9._/:-]*")


def isolate(text, lang):
    """In Arabic text, keep Latin/number runs (codes, model numbers) in their own direction."""
    safe = esc(text)
    if lang != "ar":
        return safe
    return CODE_RUN.sub(lambda m: '<bdi dir="ltr">%s</bdi>' % m.group(0), safe)


def market_name(code, lang):
    m = DATA["markets"][code]
    return m[lang]


def rules_of(market):
    out = [r for r in DATA["rules"] if r["market"] == market]
    out.sort(key=lambda r: r["id"])
    return out


def area_name(code, lang):
    return DATA["areas"][code][lang]


# ---------- markdown ----------

def write_markdown():
    docs = {
        "SA": ("saudi-arabia", "Saudi Arabia", "السعودية"),
        "AE": ("uae", "United Arab Emirates", "الإمارات العربية المتحدة"),
        "EG": ("egypt", "Egypt", "مصر"),
        "ALL": ("app-stores", "App store review (Apple and Google)", "مراجعة المتجرين (آبل وجوجل)"),
    }
    for lang in ("en", "ar"):
        d = os.path.join(ROOT, "references", lang)
        os.makedirs(d, exist_ok=True)
        for market, (slug, en_name, ar_name) in docs.items():
            name = en_name if lang == "en" else ar_name
            regs = DATA["markets"][market]["regulators"]
            lines = [f"# {name}", ""]
            lines.append(f"*{DATA['meta']['checked']} - {len(rules_of(market))} rules - {regs}*")
            lines.append("")
            for r in rules_of(market):
                title = r["title_en"] if lang == "en" else r["title_ar"]
                body = r["en"] if lang == "en" else r["ar"]
                src = r["source"]
                sname = src["name_en"] if lang == "en" else src["name_ar"]
                sev = SEV[r["severity"]][lang]
                lines.append(f"## {r['id']} - {title}")
                lines.append(f"`{sev}` - {area_name(r['area'], lang)}")
                lines.append("")
                lines.append(body)
                lines.append("")
                lines.append(f"**{T[lang]['source']}:** {sname} - <{src['url']}>")
                lines.append("")
                lines.append(f"> {src['quote']}")
                lines.append("")
                note = r.get("note_en" if lang == "en" else "note_ar")
                if note:
                    lines.append(f"*{T[lang]['note']}:* {note}")
                    lines.append("")
            with open(os.path.join(d, slug + ".md"), "w", encoding="utf-8") as f:
                f.write("\n".join(lines).rstrip() + "\n")
        # index
        idx = [f"# {'References' if lang == 'en' else 'المراجع'}", ""]
        for market, (slug, en_name, ar_name) in docs.items():
            nm = en_name if lang == "en" else ar_name
            idx.append(f"- [{nm}]({slug}.md) - {len(rules_of(market))}")
        with open(os.path.join(d, "README.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(idx) + "\n")


# ---------- html ----------

def rule_html(r, lang):
    title = r["title_en"] if lang == "en" else r["title_ar"]
    body = r["en"] if lang == "en" else r["ar"]
    src = r["source"]
    sname = src["name_en"] if lang == "en" else src["name_ar"]
    note = r.get("note_en" if lang == "en" else "note_ar")
    sev = SEV[r["severity"]][lang]
    parts = [
        f'<article class="rule" id="{r["id"]}">',
        '<div class="rule-head">',
        f'<span class="rid">{r["id"]}</span>',
        f'<h3>{isolate(title, lang)}</h3>',
        f'<span class="sev sev-{r["severity"]}">{esc(sev)}</span>',
        "</div>",
        f'<p class="area">{esc(area_name(r["area"], lang))}</p>',
        f"<p>{esc(body)}</p>",
        f'<p class="src"><span class="lbl">{esc(T[lang]["source"])}</span> <a href="{esc(src["url"])}" rel="noreferrer noopener" target="_blank">{isolate(sname, lang)}</a></p>',
        f'<blockquote>{esc(src["quote"])}</blockquote>',
    ]
    if note:
        parts.append(f'<p class="note"><span class="lbl">{esc(T[lang]["note"])}</span> {esc(note)}</p>')
    parts.append("</article>")
    return "\n".join(parts)


def page(lang):
    t = T[lang]
    rtl = lang == "ar"
    total = len(DATA["rules"])
    nav = []
    sections = []
    for market in MARKET_ORDER:
        rs = rules_of(market)
        nav.append(f'<a href="#{market.lower()}">{esc(market_name(market, lang))} <span>{len(rs)}</span></a>')
        sections.append(
            f'<section id="{market.lower()}">'
            f'<h2>{esc(market_name(market, lang))}</h2>'
            f'<p class="regs">{esc(DATA["markets"][market]["regulators"])}</p>'
            + "\n".join(rule_html(r, lang) for r in rs)
            + "</section>"
        )
    body = f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t['site_title'])}</title>
<meta name="description" content="{esc(t['tagline'])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap">
<meta name="theme-color" content="#0a0b0d">
<link rel="stylesheet" href="{'../' if rtl else ''}assets/style.css">
</head>
<body>
<header class="top">
  <div class="wrap">
    <div class="brand">MENA<span>/</span>compliance</div>
    <a class="lang" href="{t['lang_href']}">{esc(t['lang_switch'])}</a>
  </div>
</header>
<main class="wrap">
  <section class="hero">
    <h1>{esc(t['site_title'])}</h1>
    <p class="tag">{esc(t['tagline'])}</p>
    <ul class="stats">
      <li><b>{total}</b> {esc(t['stats'])}</li>
      <li><b>3</b> {esc(t['markets'])}</li>
      <li><b>2</b> {esc(t['stores'])}</li>
      <li><b>{DATA['meta']['checked']}</b> {esc(t['checked'])}</li>
    </ul>
  </section>
  <section class="intro">
    <h2>{esc(t['what'])}</h2>
    <p>{esc(t['what_p1'])}</p>
    <p>{esc(t['what_p2'])}</p>
    <p class="muted">{esc(t['what_p3'])}</p>
  </section>
  <nav class="toc">{''.join(nav)}</nav>
  {''.join(sections)}
  <section class="tool">
    <h2>{esc(t['checker'])}</h2>
    <p>{esc(t['checker_p'])}</p>
    <pre><code>{esc(t['checker_usage'])}</code></pre>
  </section>
  <section class="method">
    <h2>{esc(t['method'])}</h2>
    <p>{esc(t['method_p'])}</p>
    <h3>{esc(t['limits'])}</h3>
    <p>{esc(t['limits_p'])}</p>
  </section>
</main>
<footer><div class="wrap">{esc(t['footer'])}</div></footer>
</body>
</html>
"""
    return body


def write_html():
    with open(os.path.join(ROOT, "docs", "index.html"), "w", encoding="utf-8") as f:
        f.write(page("en"))
    with open(os.path.join(ROOT, "docs", "ar", "index.html"), "w", encoding="utf-8") as f:
        f.write(page("ar"))
    with open(os.path.join(ROOT, "docs", "rules.json"), "w", encoding="utf-8") as f:
        json.dump(DATA, f, ensure_ascii=False, indent=2)
    open(os.path.join(ROOT, "docs", ".nojekyll"), "w").close()


if __name__ == "__main__":
    DATA = json.load(open(os.path.join(ROOT, "rules", "rules.json"), encoding="utf-8"))
    write_markdown()
    write_html()
    print("built", len(DATA["rules"]), "rules")
