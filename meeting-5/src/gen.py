import json, re, html

LATIN = re.compile(r"[A-Za-z0-9$°µΩ@][A-Za-z0-9$%°µΩ.,:\/+#&@_'’-]*(?:\s+[A-Za-z0-9$°µΩ@][A-Za-z0-9$%°µΩ.,:\/+#&@_'’-]*)*")

def r(t):
    """escape + isolate Latin runs (raw slides don't get the builder's treatment)"""
    out, last = [], 0
    for m in LATIN.finditer(t):
        out.append(html.escape(t[last:m.start()], quote=True))
        out.append(f'<span dir="ltr">{html.escape(m.group(0), quote=True)}</span>')
        last = m.end()
    out.append(html.escape(t[last:], quote=True))
    return ''.join(out)

def head(eyebrow, title, sub=None):
    s = f'<div class="hd"><div class="eyebrow"><span class="dot"></span>{r(eyebrow)}</div><h1 class="title">{title}</h1>'
    if sub: s += f'<p class="sub">{sub}</p>'
    return s + '</div>'

def take(t):
    return f'<div class="take" style="margin-top:32px;font-size:30px;">{t}</div>'

def acc(t):
    return f'<span class="spec">{r(t)}</span>'

COPY = ('<button type="button" class="chip copy-btn" style="background:var(--c1);color:#fff;border:0;cursor:pointer;font-family:inherit;" '
        'onmouseup="this.blur()" onclick="var b=this,t=b.parentNode.parentNode.querySelector(\'.prompt\').innerText;'
        'navigator.clipboard.writeText(t).then(function(){b.textContent=\'הועתק\';setTimeout(function(){b.textContent=\'העתקה\'},1600)})">העתקה</button>')
PRINT_CSS = '<style>@media print{.copy-btn{display:none!important}}</style>'

def prompt_box(label, text, fs=30):
    return (f'<div class="glass fx col" style="flex:1;padding:36px 52px;gap:30px;min-height:0;justify-content:center;">'
            f'<div class="fx ac jb"><span class="chip" style="background:var(--bg-2);color:var(--c5);">{r(label)}</span>{COPY}</div>'
            f'<p class="prompt ink-t fw5" style="white-space:pre-wrap;font-size:{fs}px;line-height:1.5;margin:0;">{r(text)}</p></div>')

def stage(inner):
    return f'<div class="f1 fx col" style="margin-top:36px;min-height:0;">{inner}</div>'

ROLES = [
    ("ניהול קהילה ותוכניות", 1, """אני מוביל/ה את תחום הקהילה והתוכניות בעמותת "חלאסרטן" (רשת תמיכה וקהילה לחולי ומחלימי סרטן צעירים בגילאי 18-44).
הצוות שלי מפיק מענים רגשיים, מפגשי קהילה, מדריכי מיצוי זכויות וליווי לחדשים.
כתוב תמיד בעברית ישירה, אנושית ובגובה העיניים — בלי קלישאות רפואיות מתנשאות ובלי "פילרים".
כשאתה מנסח תוכן לקהילה או סיכום תוכנית, פתח בצורך האמיתי של הצעירים לפני הפתרון התפעולי.
סמן תמיד הנחות שדורשות בדיקה רגישה או אישור צוות מקצועי לפני פרסום."""),
    ("גיוס משאבים וקרנות", 3, """אני מוביל/ה את תחום גיוס המשאבים, השותפויות והקרנות בעמותת "חלאסרטן".
אנחנו מגישים בקשות מענקים לקרנות בארץ ובחו"ל, בונים הצעות שותפות לחברות עסקיות ומפיקים דוחות אימפקט לתורמים.
התאם את ברירת המחדל שלך לכתיבה מבוססת-נתונים, ממוקדת תוצאות (Impact) ומשכנעת.
לכל נתון ציין מסמך, עמוד או תא אם זמין. אם אין אסמכתא, כתוב 'לא נמצא במקור'.
הדגש תמיד את הערך הייחודי של חלאסרטן בטיפול בצעירים חולי ומחלימי סרטן."""),
    ("מנכ\"לות, כספים ותפעול", 5, """אני בצוות הניהול והכספים של עמותת "חלאסרטן" (ע"ר).
אנחנו מנהלים תקציבי תוכניות, דוחות ביצוע מול תקציב, התקשרויות ספקים ודיווחים לוועד המנהל.
התאם את התשובות שלך לתקצירי מנהלים חדים, טבלאות השוואה ברורות ושורה תחתונה כספית בראש המסמך.
הצף תמיד סיכונים תזרימיים, חריגות תקציביות או סעיפים שחסרה בהם אסמכתא.
הפרד חישוב שלך מנתון שהופיע במסמך. אם אין אסמכתא, כתוב 'לא נמצא במקור'."""),
]

def roles_slide():
    cols = []
    for name, c, text in ROLES:
        cols.append(f'<div class="glass fx col" style="flex:1;padding:30px 34px;gap:18px;min-width:0;border-top:6px solid var(--c{c});">'
                    f'<div class="fx ac jb" style="gap:12px;"><span class="ink-t fw8" style="font-size:30px;">{r(name)}</span>{COPY}</div>'
                    f'<p class="prompt ink-t fw5" style="white-space:pre-wrap;font-size:25px;line-height:1.5;margin:0;">{r(text)}</p></div>')
    return PRINT_CSS + head("דוגמאות · Instructions for Claude", f'כך נראית תוצאה של ראיון: {acc("דוגמה לכל תפקיד")}',
                            r("להשוואה עם מה שקיבלתם, או להעתקה כנקודת פתיחה")) + \
        stage(f'<div class="fx" style="flex:1;gap:28px;min-height:0;">{"".join(cols)}</div>')

TOKENS = ["ח", "ל", "א", "ס", "ר", "ט", "ן", "מ", "ח", "ב", "ר", "ת", " ", "צ", "ע", "י", "ר", "ים", " ", "ח", "ו", "ל", "ים", " ", "ו", "מ", "ח", "ל", "י", "מ", "ים"]

def tokens_slide():
    chips = ''.join(f'<span class="chip" style="font-size:40px;padding:16px 26px;background:var(--c{(i % 5) + 1});color:#fff;">{t}</span>' for i, t in enumerate(TOKENS))
    words = ''.join(f'<span class="chip" style="font-size:44px;padding:16px 30px;background:#fff;color:var(--ink);border:2px solid var(--c4);">{w}</span>' for w in "חלאסרטן מחברת צעירים חולים".split())
    row = lambda lbl, inner: (f'<div class="fx col" style="gap:22px;"><span class="muted fw7" style="font-size:28px;">{lbl}</span>'
                              f'<div class="fx wrap" style="gap:16px;">{inner}</div></div>')
    body = (f'<div class="glass fx col" style="flex:1;padding:44px 64px;justify-content:space-evenly;">'
            f'{row("איך אנחנו קוראים: 4 מילים", words)}{row("איך Claude קורא: 9 טוקנים", chips)}</div>')
    return head("מושגי יסוד", f'מודל שפה לא קורא מילים. הוא קורא {acc("טוקנים")}',
                "בעברית כל מילה מתפרקת ל-2 עד 4 טוקנים, באנגלית בערך טוקן למילה.") + stage(body) + \
        take(f'כל טוקן שנכנס וכל טוקן שיוצא <span class="hi">נספר במכסה</span> שלכם.')

CW = {
    "d": ("1. התוצר", 1, ["רשימה מדורגת עם המלצות והערות", "מסמך מנהלים של 2 עמודים", "שקף מסכם לישיבת הוועד המנהל", "טבלת השוואת תוכניות ותקציב"]),
    "i": ("2. המקורות", 3, ["תיקיית משובי קהילה ופעילויות רבעון 3", "הדוח של הרבעון הקודם כתבנית ייחוס לעיצוב", "קבצי ה-PDF של בקשות התמיכה והמענקים בלבד", "סיכומי ישיבות פרויקט המנטורינג"]),
    "n": ("3. דגש והקשר", 5, ["קהל היעד הוא הנהלת חלאסרטן בריטריט התכנון השנתי שמחליטה אילו תוכניות להרחיב", "פתח ישר בשורה התחתונה ובהמלצה המעשית המובילה", "סמן בבירור כל נתון שחסר או שלא ניתן לאמת מתוך הקבצים"]),
}

CW_TAIL = ' ציין מקור לכל נתון וסמן חוסרים. טיוטה בלבד, ללא שינוי במקור וללא שליחה.'

def cowork_slide():
    rows = []
    for g, (lbl, c, opts) in CW.items():
        btns = ''.join(
            f'<button type="button" class="chip cw" data-g="{g}" data-c="{c}" data-v="{html.escape(o, quote=True)}" onmouseup="this.blur()" '
            f'style="font-family:inherit;cursor:pointer;font-size:22px;font-weight:700;border:2px solid var(--c{c});'
            f'background:{"var(--c%d)" % c if k == 0 else "#fff"};color:{"#fff" if k == 0 else "var(--ink)"};">{r(o)}</button>'
            for k, o in enumerate(opts))
        rows.append(f'<div class="fx ac" style="gap:24px;"><span class="fw8" style="font-size:28px;color:var(--c{c});width:210px;flex-shrink:0;">{lbl}</span>'
                    f'<div class="fx wrap" style="gap:12px;">{btns}</div></div>')
    first = {g: v[2][0] for g, v in CW.items()}
    prompt = f'תכין לי {first["d"]} על בסיס {first["i"]} — {first["n"]}.' + CW_TAIL
    out = (f'<div class="glass fx col" style="padding:28px 44px;gap:20px;">{"".join(rows)}</div>'
           f'<div class="inkcard fx col" style="margin-top:24px;padding:28px 44px;gap:14px;flex:1;justify-content:center;">'
           f'<div class="fx ac jb"><span class="chip" style="background:rgba(255,255,255,.14);color:var(--on-dark);">הפרומפט למשימה</span>{COPY}</div>'
           f'<p class="prompt cw-out fw6" style="font-size:27px;line-height:1.45;margin:0;color:var(--on-dark);">{r(prompt)}</p></div>')
    script = """<script>(function(){
var sel={d:0,i:0,n:0};var TAIL=" """ + CW_TAIL.strip() + """";
function upd(){var v={};document.querySelectorAll('.cw').forEach(function(b){var on=b.dataset.on==='1';
b.style.background=on?'var(--c'+b.dataset.c+')':'#fff';b.style.color=on?'#fff':'var(--ink)';if(on)v[b.dataset.g]=b.dataset.v;});
document.querySelector('.cw-out').textContent='תכין לי '+v.d+' על בסיס '+v.i+' — '+v.n+'.'+TAIL;}
document.querySelectorAll('.cw').forEach(function(b,i){if(b.previousElementSibling===null)b.dataset.on='1';
b.addEventListener('click',function(){document.querySelectorAll('.cw[data-g="'+b.dataset.g+'"]').forEach(function(x){x.dataset.on='0'});b.dataset.on='1';upd();});});
upd();})();</script>"""
    return PRINT_CSS + head("תרגול · נוסחת משימה", f'תוצר + מקורות + {acc("דגש")}',
                            "אם שמרתם הנחיות אישיות, הוסיפו עכשיו את פרטי המשימה. לחצו על אפשרות בכל שורה.") + stage(out) + script

def prompt_slide(eyebrow, title, sub, label, text, takeaway, fs=30):
    return PRINT_CSS + head(eyebrow, title, sub) + stage(prompt_box(label, text, fs)) + (take(takeaway) if takeaway else '')

REVERSE = """אני חבר/ת הנהלה בעמותת 'חלאסרטן' (קהילה ותמיכה לחולי ומחלימי סרטן צעירים). אני רוצה שתעזור לי לנסח את ה-Personal Instructions שלך כדי שתכיר אותי, את תפקידי ואת סגנון העבודה שלי.
ראיין אותי עכשיו באמצעות 10 שאלות ממוקדות (שאל אותן בשני סבבים של 5 שאלות) על תחומי האחריות שלי, סוגי המסמכים שאני כותב/ת, הטון המועדף עליי והדברים שחשוב לי להימנע מהם. בסיום הראיון, כתוב לי בלוק Instructions מוכן להעתקה להגדרות הקבועות שלך."""

SKILL_PROMPT = """בוא ניצור Skill בשם halasartan-presentation למצגות הנהלה בעברית.
הסקיל מיועד לבקשות להפוך מסמך או נקודות למצגת ממותגת של חלאסרטן.
לפני ההכנה שאל מה קהל היעד, מה ההחלטה המבוקשת, כמה שקפים נדרשים,
והאם יש לוגו, פלטת צבעים ומסמכי מקור מאושרים. אל תמציא נתונים או לוגו.

כלול ב-SKILL.md שם, תיאור שמסביר מתי להפעיל את הסקיל, הוראות ובדיקות איכות.
הפרד בין עובדות, המלצות וחוסרים. לכל מספר צרף מקור או סמן שהוא לא אומת.
כתוב בעברית ישירה ורגישה, בלי פרטים מזהים של חברי קהילה.
פתח בשורה התחתונה וסיים בהחלטה הנדרשת, באחראי ובמועד אם צוינו.

התוצר: קובץ HTML אחד עצמאי עם לוגו מאושר מוטמע אם סופק, RTL,
טיפול במונחים באנגלית, ניווט במקלדת ו-CSS להדפסה של שקף אחד בכל עמוד.
צרף בדיקות לגלישת טקסט, כיווניות, נכסים חסרים ותצוגת הדפסה.
ארוז את הסקיל בתיקייה ובקובץ ZIP להתקנה והכן דוגמה של שלושה שקפים מנתונים מדומים.
ציין אילו בדיקות ביצעת בפועל ואילו נדרשות ממני. אל תפרסם או תשתף דבר."""

meta = {
    "title": "להפוך את Claude לשותף עבודה · הנהלת חלאסרטן",
    "lang": "he", "dir": "rtl", "font": "Heebo",
    "author": "עמית רוזן",
    "logo": "assets/halasartan-logo.png", "logoSize": [205, 90], "logoOffset": [104, 40],
    "timer": False,
    "tokens": {
        "c1": "#C2185B", "c2": "#DE4681", "c3": "#F06A9B", "c4": "#FFB3CF", "c5": "#8E3B63", "c6": "#5E5257",
        "ink": "#2B2326", "ink2": "#3A2F33", "muted": "#6E6267", "bg": "#FFF7FA", "bg2": "#FBE6EE", "highlight": "#FF9CC2",
        "accent": "linear-gradient(135deg, #B0124F 0%, #DE4681 55%, #F06A9B 100%)",
        "accentOnDark": "linear-gradient(135deg, #F06A9B 0%, #FF9CC2 55%, #FFD1E2 100%)"
    }
}


# ---------- visual helpers (bento cards in the style of meetings 2 and 4) ----------
def icard(icon, title, text, c, extra='', fs=31, style='', raw=False):
    return (f'<div class="glass fx col" style="flex:1;min-width:0;padding:40px 42px;gap:24px;justify-content:center;border-top:7px solid var(--c{c});{style}">'
            f'<span style="font-size:76px;line-height:1;">{icon}</span>'
            f'<span class="fw8" style="font-size:42px;color:var(--c{c});">{r(title)}</span>'
            f'<p class="ink-t fw5" style="font-size:{fs}px;line-height:1.45;margin:0;">{text if raw else r(text)}</p>{extra}</div>')

def foot(text, c):
    return (f'<div class="fw7" style="margin-top:8px;padding-top:18px;border-top:2px dashed var(--c4);font-size:27px;color:var(--c{c});">{r(text)}</div>')

def row(*cards, gap=28):
    return f'<div class="fx" style="flex:1;gap:{gap}px;min-height:0;">{"".join(cards)}</div>'

def quote(t, fs=27):
    return (f'<div style="background:var(--ink);color:var(--on-dark);border-radius:14px;padding:20px 28px;font-size:{fs}px;line-height:1.5;font-weight:500;">{t}</div>')

def tag(t, good):
    bg = 'var(--c1)' if good else 'var(--c6)'
    return f'<span class="chip" style="background:{bg};color:#fff;font-size:24px;">{t}</span>'

def icards_slide(eyebrow, title, sub, cards, takeaway=None):
    return head(eyebrow, title, sub) + stage(row(*cards)) + (take(takeaway) if takeaway else '')

def agenda_slide():
    items = [("🧠", "איך Claude חושב", "טוקנים, פרומפטים, ו-Instructions שמכירים אתכם", 1, "תרגול: הראיון ההפוך"),
             ("🛠️", "משאלה למשימה", "מודלים, קבצים והרשאות", 3, "תרגול: טבלת החלטות"),
             ("📁", "פרויקטים ותזמון", "Projects, משימות מתוזמנות וארבע שכבות", 5, None),
             ("⚡", "יכולות", "סקילים, קונקטורים, פלאגינים ו-Chrome", 2, "תרגול: סקיל מצגות"),
             ("🎯", "השולחן שלכם", "מפצחים יחד משימה אמיתית מהעבודה", 1, "תרגול: Use Cases")]
    cards = []
    for i, (ic, t, x, c, ex) in enumerate(items, 1):
        cards.append(f'<div class="glass fx col" style="flex:1;min-width:0;padding:30px 30px;gap:16px;border-top:7px solid var(--c{c});">'
                     f'<div class="fx ac jb"><span style="font-size:68px;line-height:1;">{ic}</span><span class="numchip" style="background:var(--c{c});">{i}</span></div>'
                     f'<span class="fw8" style="font-size:38px;color:var(--ink);margin-top:14px;">{r(t)}</span>'
                     f'<p class="muted fw5" style="font-size:28px;line-height:1.4;margin:0;">{r(x)}</p>'
                     + (f'<span class="chip" style="margin-top:auto;background:var(--bg-2);color:var(--c5);font-size:21px;">{r(ex)}</span>' if ex else '') + '</div>')
    return head("מה הולך לקרות היום", f'שעתיים, חמישה פרקים, {acc("ארבעה תרגולים")}') + stage(row(*cards, gap=22)) + \
        take('בסוף המפגש כל אחד יוצא עם <span class="hi">תהליך אחד שכבר עובד</span>.')

def llm_slide():
    models = ''.join(f'<span class="chip" style="font-size:28px;padding:10px 22px;{st}">{m}</span>' for m, st in
                     [("ChatGPT", "background:#fff;color:var(--muted);border:2px solid var(--c4);"), ("Claude", "background:var(--c1);color:#fff;"), ("Gemini", "background:#fff;color:var(--muted);border:2px solid var(--c4);")])
    card = lambda c, f: f'<div class="glass fx col" style="flex:{f};min-width:0;padding:38px 44px;gap:24px;border-top:7px solid var(--c{c});">'
    llm = (card(5, 1) + f'<span class="fw8" style="font-size:38px;color:var(--c5);">🧠 מה זה LLM?</span>'
           f'<span class="ink-t fw7" style="font-size:28px;" dir="ltr">Large Language Model</span>'
           f'<p class="ink-t fw5" style="font-size:30px;line-height:1.45;margin:0;">מודל שפה גדול: קרא המון טקסט, ולמד מה בדרך כלל בא אחרי מה. כולם עוזרים שמבוססים על מודלי שפה, כל אחד בנוי קצת אחרת.</p>'
           f'<div class="fx wrap" style="gap:12px;" dir="ltr">{models}</div>'
           f'<p class="muted fw6" style="font-size:27px;line-height:1.4;margin:0;margin-top:auto;">לא מוח אנושי, אלא מנוע שמחשב אילו טוקנים יכולים לבוא עכשיו, ובאיזו הסתברות.</p></div>')
    bars = [("שטיח", 61, 1), ("ספה", 24, 3), ("כיסא", 9, 5)]
    b = ''.join(f'<div class="fx ac" style="gap:18px;"><span class="ink-t fw7" style="font-size:30px;width:96px;">{w}</span>'
                f'<div style="flex:1;height:28px;border-radius:999px;background:var(--bg-2);"><div style="width:{v}%;height:100%;border-radius:999px;background:var(--c{c});"></div></div>'
                f'<span class="fw8" style="font-size:30px;color:var(--c{c});width:76px;">{v}%</span></div>' for w, v, c in bars)
    right = (card(3, 1.1) + f'<span class="fw8" style="font-size:38px;color:var(--c3);">✍️ איך Claude כותב</span>'
             f'<p class="ink-t fw5" style="font-size:30px;line-height:1.4;margin:0;">מחשב הסתברות לכל המשך, בוחר אחד, מוסיף וחוזר על התהליך:</p>'
             f'{quote("״החתול ישב על ה___״", 34)}<div class="fx col" style="gap:18px;">{b}</div>'
             f'<span class="muted" style="font-size:22px;margin-top:auto;">המספרים להמחשה בלבד</span></div>')
    return head("מושגי יסוד", f'Claude מבוסס על מודל שפה: הוא {acc("בוחר את ההמשך")}') + stage(row(llm, right, gap=28)) + \
        take('🤔 ומה בדיוק הוא מוסיף? <span class="hi">יחידות טקסט שנקראות טוקנים</span>: לפעמים מילה, לפעמים חלק ממילה.')

def tokens_slide2():
    def tchip(i, t):
        if t == " ":
            return '<span class="chip" style="font-size:30px;padding:8px 10px;min-width:38px;background:transparent;border:2px dashed rgba(255,255,255,.45);">&nbsp;</span>'
        faded = t.endswith("~")
        return f'<span class="chip" style="font-size:30px;padding:8px 16px;background:var(--c{(i % 5) + 1});color:#fff;{"opacity:.5;" if faded else ""}">{t.rstrip("~")}</span>'
    chips = ''.join(tchip(i, t) for i, t in enumerate(TOKENS))
    words = ''.join(f'<span class="chip" style="font-size:32px;padding:9px 22px;background:#fff;color:var(--ink);border:2px solid var(--c4);">{w}</span>' for w in "חלאסרטן מחברת צעירים חולים ומחלימים".split())
    star = '<span style="color:var(--c1);font-weight:800;">*</span>'
    main = (f'<div class="glass fx col" style="flex:1.9;min-width:0;padding:38px 44px;gap:22px;border-top:7px solid var(--c1);">'
            f'<span class="muted fw7" style="font-size:27px;">אתם כותבים 5 מילים:</span><div class="fx wrap" style="gap:12px;">{words}</div>'
            f'<span class="muted fw7" style="font-size:27px;">ובטוקנים, לפי אומדן{star}:</span>'
            f'<div class="fx wrap" style="gap:8px;padding:20px;border-radius:16px;background:var(--ink);">{chips}</div>'
            f'<span class="ink-t fw8" style="font-size:32px;">{r("5 מילים, " + str(len(TOKENS)) + " טוקנים:")} <span style="color:var(--c1);">הרבה יותר מ-5</span></span>'
            f'<p class="muted fw5" style="font-size:23px;line-height:1.4;margin:0;margin-top:auto;">{star} אומדן מכלי חיצוני (Lunary), לא מדידה ב-Claude. החלוקה תלויה בטקסט ובמודל.</p></div>')
    pts = ["יחידת הטקסט הקטנה ש-Claude עובד איתה.", "יכול להיות מילה, חלק ממילה, אות או רווח.", "אין יחס קבוע: הפירוק תלוי בשפה, בטקסט ובמודל."]
    pl = ''.join(f'<div class="fx" style="gap:16px;align-items:baseline;"><span class="bullet" style="background:var(--c{c});width:16px;height:16px;flex-shrink:0;"></span>'
                 f'<span class="ink-t fw6" style="font-size:30px;line-height:1.4;">{r(t)}</span></div>' for t, c in zip(pts, [1, 3, 5]))
    side = (f'<div class="glass fx col" style="flex:1;min-width:0;padding:38px 40px;gap:30px;justify-content:center;border-top:7px solid var(--c5);">'
            f'<span class="fw8" style="font-size:38px;color:var(--c5);">🧩 מה זה טוקן?</span>{pl}</div>')
    return head("מושגי יסוד · טוקנים", f'אתם שולחים הודעה ל-Claude. {acc("איך הוא קורא אותה?")}') + stage(row(main, side, gap=28)) + \
        take('טוקנים ממלאים את <span class="hi">חלון ההקשר</span> ומשפיעים על השימוש, וכל מילה בפרומפט מכוונת את ההמשך.')

def prompt_merged_slide():
    comps = [("תפקיד", "Role", "מי אתם ומה המומחיות?", True), ("הקשר", "Context", "חלאסרטן וקהל היעד", True),
             ("הוראה", "Instruction", "מה המשימה היום?", False), ("נתוני קלט", "Input", "המסמך או הנתונים", False),
             ("פורמט וטון", "Output", "בגובה העיניים, מבנה מועדף", True)]
    rows = ''.join(
        f'<div class="fx ac" style="gap:16px;"><span class="numchip" style="background:var(--c{1 if fx else 6});width:46px;height:46px;font-size:24px;">{i}</span>'
        f'<div class="fx col" style="flex:1;gap:2px;"><span class="ink-t fw8" style="font-size:31px;">{r(n)} <span class="muted fw6" style="font-size:23px;" dir="ltr">{e}</span></span>'
        f'<span class="muted fw5" style="font-size:25px;">{r(q)}</span></div>'
        + ('<span class="chip" style="background:var(--c1);color:#fff;font-size:22px;">לרוב קבוע</span>' if fx else
           '<span class="chip" style="background:#fff;color:var(--c6);border:2px solid var(--c6);font-size:22px;">משתנה</span>') + '</div>'
        for i, (n, e, q, fx) in enumerate(comps, 1))
    comp = (f'<div class="glass fx col" style="flex:.68;min-width:0;padding:28px 34px;gap:16px;justify-content:center;border-top:7px solid var(--c5);">'
            f'<span class="fw8" style="font-size:34px;color:var(--c5);">🧱 5 המרכיבים</span>{rows}</div>')
    def dcard(icon, title, text, c):
        return (f'<div class="glass fx col" style="flex:1;min-width:0;padding:22px 30px;gap:10px;justify-content:center;border-top:7px solid var(--c{c});">'
                f'<span class="fw8" style="font-size:30px;color:var(--c{c});">{icon} {r(title)}</span>'
                f'<span class="ink-t fw5" style="font-size:26px;line-height:1.38;">{r(text)}</span></div>')
    defs = (f'<div class="fx" style="gap:22px;flex:.52;min-height:0;">'
            f'{dcard("💬", "ההוראות שנותנים ל-Claude", "הטקסט שכותבים לו: שאלה, בקשה, הוראה או הקשר. הכל פרומפט.", 1)}'
            f'{dcard("🔗", "הקשר למודל שפה", "הפרומפט מתפרק לטוקנים, ומודל השפה מנחש מהם את ההמשך. לכן כל מילה מכוונת את התשובה.", 3)}</div>')
    hi = lambda t: f'<span style="color:var(--highlight);font-weight:800;">{r(t)}</span>'
    bad = (f'<div class="glass fx col" style="flex:.8;min-width:0;padding:24px 30px;gap:14px;justify-content:center;border-top:7px solid var(--c6);">'
           f'<div>{tag("✗ פרומפט עמום", False)}</div>{quote(r("״תכתוב לי פוסט לקהילה על מפגש זכויות חדש.״"), 28)}'
           f'<span class="muted fw6" style="font-size:24px;">טקסט גנרי ומנותק</span></div>')
    good_q = ('״' + hi("אני מנהל/ת הקהילה בחלאסרטן (צעירים חולי סרטן 18-44).") + ' ' + hi("כתוב בעברית ישירה ובגובה העיניים, בלי קלישאות.") + ' '
              + r("נסח פוסט שמזמין למפגש מיצוי זכויות ביום ג׳, עם 3 סיבות למה שווה להגיע. השתמש רק בפרטי ההזמנה המצורפת. אם חסר תאריך מלא, קישור או תוכן המפגש, שאל אותי לפני הניסוח.") + '״')
    good = (f'<div class="glass fx col" style="flex:1.3;min-width:0;padding:24px 30px;gap:14px;justify-content:center;border-top:7px solid var(--c1);">'
            f'<div>{tag("✓ פרומפט מלא", True)}</div>{quote(good_q, 22)}'
            f'<span class="ink-t fw6" style="font-size:24px;">המודגש = ההקשר: מי, למי ובאיזה טון</span></div>')
    ex = f'<div class="fx" style="gap:22px;flex:1;min-height:0;">{bad}{good}</div>'
    leftcol = f'<div class="fx col" style="flex:1.3;min-width:0;gap:22px;min-height:0;">{defs}{ex}</div>'
    return head("הנדסת פרומפטים", f'מה זה {acc("פרומפט")}?') + stage(row(comp, leftcol, gap=24)) + \
        take('פרומפט טוב = תקשורת טובה: ככל שההקשר מדויק יותר, <span class="hi">התוצאה טובה יותר</span>.')

def context_slide():
    import base64
    img = base64.b64encode(open('assets/context-meter.png', 'rb').read()).decode()
    def src(icon, title, text, c):
        return (f'<div class="glass fx col" style="flex:1;min-width:0;padding:30px 40px;gap:12px;justify-content:center;border-top:7px solid var(--c{c});">'
                f'<span class="fw8" style="font-size:38px;color:var(--c{c});">{icon} {r(title)}</span>'
                f'<span class="ink-t fw5" style="font-size:30px;line-height:1.4;">{r(text)}</span></div>')
    plus = '<span class="fw8" style="font-size:72px;line-height:1;color:var(--c3);align-self:center;">+</span>'
    top = (f'<div class="fx" style="gap:22px;flex:1;min-height:0;">'
           f'{src("📤", "מה שאנחנו שולחים", "הודעות, מסמכים, קבצים ותמונות", 1)}{plus}'
           f'{src("💬", "מה ש-Claude עונה", "כל התשובות שהוא כותב לנו בחזרה", 5)}</div>')
    bottom = (f'<div class="glass fx ac" style="flex:1;min-height:0;gap:48px;padding:24px 48px;border-top:7px solid var(--c3);">'
              f'<div class="fx col" style="flex:1;gap:10px;"><span class="fw8" style="font-size:38px;color:var(--c3);">📊 כך זה נראה ב-Claude</span>'
              f'<span class="ink-t fw5" style="font-size:30px;line-height:1.4;">{r("בדוגמה: 335.2K מתוך 1M, כ-34%. זו לא יתרת המנוי.")}</span></div>'
              f'<img src="data:image/png;base64,{img}" alt="מד ההקשר ב-Claude: 34% בשימוש, 335.2k מתוך 1M" '
              f'style="height:100%;max-height:170px;width:auto;border-radius:12px;border:1px solid var(--c4);background:#fff;padding:10px 16px;box-sizing:content-box;"></div>')
    return head("חלון ההקשר", f'כמה מידע Claude יכול להחזיק {acc("מול העיניים")}?',
                "חלון ההקשר הוא שולחן העבודה של השיחה: כל מה שנכנס וכל מה שיוצא.") + \
        stage(f'<div class="fx col" style="flex:1;gap:24px;min-height:0;">{top}{bottom}</div>') + \
        take('הגודל תלוי במודל ובתוכנית: <span class="hi">200K, 500K או 1M</span>. נושא חדש ולא קשור? כדאי שיחה חדשה.')

def skills_intro_slide():
    def line(icon, lead, text, c):
        return (f'<div class="fx" style="gap:18px;align-items:flex-start;"><span style="font-size:42px;line-height:1.15;">{icon}</span>'
                f'<span class="ink-t fw5" style="font-size:28px;line-height:1.4;"><span class="fw8" style="color:var(--c{c});">{r(lead)}</span> {r(text)}</span></div>')
    know = (f'<div class="glass fx col" style="flex:1.1;min-height:0;padding:26px 36px;gap:18px;justify-content:center;border-top:7px solid var(--c1);">'
            f'<span class="fw8" style="font-size:34px;color:var(--c1);">🤔 מכירים את זה?</span>'
            + line("🔁", "משימה שחוזרת על עצמה:", "סיכום שבועי, מכתב לקופת חולים, פוסט לקהילה.", 1)
            + line("💬", "שיחה ארוכה עם Claude:", "אחרי הרבה תיקונים הגעתם לתוצאה מושלמת. ובפעם הבאה? מתחילים מאפס.", 1) + '</div>')
    ask = (f'<div class="glass fx col" style="flex:.9;min-height:0;padding:26px 36px;gap:16px;justify-content:center;border-top:7px solid var(--c3);">'
           f'<span class="fw8" style="font-size:32px;color:var(--c3);">✨ במקום להדביק את אותו פרומפט ארוך, פשוט מבקשים:</span>'
           f'{quote(r("״על בסיס השיחה הזו, צור טיוטת Skill לשימוש חוזר, בלי מידע מהשיחה שאינו חיוני.״"), 27)}</div>')
    right = f'<div class="fx col" style="flex:1.05;min-width:0;gap:22px;min-height:0;">{know}{ask}</div>'
    items = [("🥕", "המרכיבים", "מה הוא מקבל מכם, ובאיזה סגנון לכתוב."), ("📋", "שלבי ההכנה", "מה עושים, ובאיזה סדר."), ("⭐", "איך נראית מנה מוצלחת", "דוגמה לתוצאה שאהבתם.")]
    its = ''.join(line(ic, t + ":", x, 5) for ic, t, x in items)
    chef = (f'<div class="glass fx col" style="flex:1;min-width:0;padding:30px 38px;gap:22px;justify-content:center;border-top:7px solid var(--c5);">'
            f'<div class="fx ac" style="gap:18px;"><span style="font-size:64px;line-height:1;">🧑‍🍳</span><div class="fx col"><span class="fw8" style="font-size:36px;color:var(--c5);">המתכון להכנת המנה המושלמת</span>'
            f'<span class="muted fw6" style="font-size:26px;">אתם כותבים, Claude מבשל</span></div></div>'
            f'{its}'
            f'<div style="background:var(--bg-2);border:2px solid var(--c4);border-radius:16px;padding:18px 24px;font-size:28px;line-height:1.4;" class="ink-t fw7">'
            f'🔥 אותו מתכון עוזר לשמור על <span style="color:var(--c1);">סדר ואיכות</span>. טועמים לפני שמגישים.</div></div>')
    return head("סקילים", f'Skill: {acc("המתכון שלכם")} ל-Claude') + stage(row(right, chef, gap=26)) + \
        take('Skill = <span class="hi">מתכון למשימה מסוימת</span>, ש-Claude שולף בדיוק כשצריך.')

def skills_example_slide():
    import base64
    img = base64.b64encode(open('assets/skill_morning_board.png', 'rb').read()).decode()
    left = (f'<div class="glass fx col" style="flex:1.2;min-width:0;min-height:0;padding:22px 26px;gap:12px;border-top:7px solid var(--c1);">'
            f'<div style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center;">'
            f'<img src="data:image/png;base64,{img}" alt="צילום מסך: לוח משימות יומי עם עמודות לביצוע, בתהליך והושלם, שנבנה אוטומטית ממיילים, יומן ומשימות" '
            f'style="max-width:100%;max-height:100%;object-fit:contain;border-radius:12px;border:1px solid var(--c4);"></div>'
            f'<span class="muted fw6" style="font-size:22px;text-align:center;">התוצאה: לוח יומי שאפשר לגרור בו משימות (נתונים לדוגמה)</span></div>')
    def li(icon, t):
        return f'<div class="fx ac" style="gap:16px;"><span style="font-size:34px;line-height:1;">{icon}</span><span class="ink-t fw6" style="font-size:27px;">{r(t)}</span></div>'
    write = (f'<div class="glass fx col" style="flex:none;padding:16px 34px;gap:8px;justify-content:center;border-top:7px solid var(--c3);">'
             f'<span class="fw8" style="font-size:30px;color:var(--c3);">✍️ מה אני כותב</span>{quote("☀️ ״תתחיל את היום שלי״", 28)}</div>')
    does = (f'<div class="glass fx col" style="flex:1;min-height:0;padding:18px 34px;gap:10px;justify-content:center;border-top:7px solid var(--c5);">'
            f'<span class="fw8" style="font-size:30px;color:var(--c5);">🤖 מה ה-Skill עושה לבד</span>'
            + li("📧", "קורא מיילים שעוד לא נקראו") + li("📅", "בודק מה יש ביומן היום") + li("✅", "אוסף משימות פתוחות") + li("🗂️", "ממיין לפי דחיפות ובונה לוח אחד")
            + '</div>')
    share = ('<div class="fx ac" style="gap:14px;padding:10px 28px;border-radius:16px;background:var(--bg-2);border:2px dashed var(--c3);flex:none;">'
             '<span style="font-size:34px;">🔌</span><span class="ink-t fw7" style="font-size:24px;line-height:1.35;">הסקיל מגדיר איך. החיבורים שאישרתם מספקים את המיילים, היומן והמשימות.</span></div>')
    right = f'<div class="fx col" style="flex:1;min-width:0;gap:18px;min-height:0;">{write}{does}{share}</div>'
    return head("סקילים · דוגמה אמיתית", f'Skill שבניתי: {acc("תדריך בוקר")}') + stage(row(right, left, gap=26)) + \
        take('חסר חיבור? הלוח צריך להציג <span class="hi">״אין גישה״</span>, לא ״אין משימות״.')

def skill_structure_slide():
    chipd = 'background:rgba(255,255,255,.14);color:var(--highlight);'
    desc = (f'<div class="fx col" style="gap:8px;">'
            f'<div><span class="chip" style="{chipd}font-size:22px;" dir="ltr">YAML: name + description</span> <span class="fw7" style="font-size:22px;color:var(--on-dark-2);">כריכת המתכון</span></div>'
            f'<span class="fw6" style="font-size:25px;line-height:1.4;color:var(--on-dark);">{r("שם: תדריך בוקר")}</span>'
            f'<span class="fw5" style="font-size:25px;line-height:1.4;color:var(--on-dark);">{r("תיאור: בונה לוח משימות יומי מהמייל, מהיומן ומהמשימות. השתמש כשהמשתמש כותב ״תתחיל את היום שלי״ או ״סיים את היום״.")}</span></div>')
    steps = ["בדוק מה ביקשו: תחילת יום או סוף יום", "אסוף מיילים, פגישות ומשימות פתוחות", "מיין: דחוף / בתהליך / בוצע", "בנה לוח אחד ברור", "אל תצטט תוכן אישי מהמיילים"]
    body = (f'<div class="fx col" style="gap:8px;">'
            f'<div><span class="chip" style="{chipd}font-size:22px;" dir="ltr">body</span> <span class="fw7" style="font-size:22px;color:var(--on-dark-2);">המתכון המלא</span></div>'
            + ''.join(f'<span class="fw5" style="font-size:25px;line-height:1.35;color:var(--on-dark);">{i}. {r(t)}</span>' for i, t in enumerate(steps, 1)) + '</div>')
    md = (f'<div class="inkcard fx col" style="flex:1.05;min-width:0;padding:26px 36px;gap:16px;justify-content:center;">'
          f'<div class="fx ac jb"><span class="fw8" style="font-size:30px;color:var(--on-dark);" dir="ltr">📄 SKILL.md</span><span class="fw6" style="font-size:22px;color:var(--on-dark-2);">בתרגום חופשי · הליבה של תיקיית הסקיל</span></div>'
          f'{desc}<div style="height:2px;background:rgba(255,255,255,.2);"></div>{body}</div>')
    def st(i, lead, text, c):
        return (f'<div class="fx" style="gap:16px;align-items:flex-start;"><span class="numchip" style="background:var(--c{c});width:46px;height:46px;font-size:24px;">{i}</span>'
                f'<span class="ink-t fw5" style="font-size:26px;line-height:1.4;"><span class="fw8" style="color:var(--c{c});">{r(lead)}</span> {r(text)}</span></div>')
    how = (f'<div class="glass fx col" style="flex:1;min-height:0;padding:26px 36px;gap:18px;justify-content:center;border-top:7px solid var(--c1);">'
           f'<span class="fw8" style="font-size:34px;color:var(--c1);">🤖 איך Claude קורא את זה?</span>'
           + st(1, "מעיין בתוכן העניינים:", "בהתחלה הוא רואה מידע מקוצר: שם ותיאור של כל סקיל.", 1)
           + st(2, "מזהה התאמה:", "כתבתם ״תתחיל את היום שלי״? התיאור אומר לו שזה הזמן.", 3)
           + st(3, "פותח את המתכון:", "כשהסקיל מתאים, הוא יכול לקרוא את ההוראות המלאות.", 5) + '</div>')
    good = (f'<div class="glass fx col" style="flex:none;padding:16px 34px;gap:6px;border-top:7px solid var(--c3);">'
            f'<span class="ink-t fw6" style="font-size:25px;">{r("description טוב = Claude יודע מתי לשלוף את המתכון.")}</span>'
            f'<span class="ink-t fw6" style="font-size:25px;">{r("body טוב = המנה יוצאת טעימה.")}</span>'
            f'<span class="muted fw6" style="font-size:23px;">{r("סקיל הוא תיקייה: SKILL.md בליבה, וקבצי עזר, תבניות וסקריפטים אופציונליים.")}</span></div>')
    right = f'<div class="fx col" style="flex:.95;min-width:0;gap:18px;min-height:0;">{how}{good}</div>'
    return head("סקילים · מבנה", f'ממה בנוי {acc("Skill")}?') + stage(row(md, right, gap=26)) + \
        take('זוכרים את הטוקנים? כך אפשר להחזיק <span class="hi">הרבה סקילים</span> בלי לטעון את כולם במלואם.')

def folders_safety_slide():
    tree = ("📁 Halasartan-Projects/\n  └─ 📁 2026-11-Donors-Event/\n       ├─ 📁 01-Raw-Materials/\n       ├─ 📁 02-Outputs/\n       └─ 📄 instructions.md")
    legend = [("01-Raw-Materials", "מסמכי מקור ונתונים"), ("02-Outputs", "מצגות, דוחות ותוצרים"), ("instructions.md", "הנחיות שמבקשים מ-Claude לקרוא")]
    lg = ''.join(f'<div class="fx ac" style="gap:14px;font-size:25px;"><span class="dot" style="background:var(--c{c});"></span><span class="ink-t fw8" dir="ltr">{a}</span><span class="muted fw5">{r(b)}</span></div>'
                 for (a, b), c in zip(legend, [1, 3, 5]))
    folder = (f'<div class="glass fx col" style="flex:1;min-width:0;padding:30px 36px;gap:18px;border-top:7px solid var(--c1);">'
              f'<div><span class="chip" style="background:var(--c1);color:#fff;font-size:26px;">📁 תיקייה ייעודית לכל פרויקט</span></div>'
              f'<pre dir="ltr" style="margin:0;background:var(--ink);color:var(--on-dark);border-radius:14px;padding:20px 26px;font-size:24px;line-height:1.5;font-family:ui-monospace,Menlo,Consolas,monospace;text-align:left;">{html.escape(tree)}</pre>'
              f'<div class="fx col" style="gap:8px;">{lg}</div>'
              f'<div class="fw7" style="margin-top:auto;font-size:25px;line-height:1.4;color:var(--c6);">{r("נותנים גישה רק לחומרים הדרושים. תיקייה לא מגבילה קונקטורים וכלים אחרים.")}</div></div>')
    def mode(dot, name, text):
        return (f'<div class="fx" style="gap:16px;align-items:flex-start;"><span style="font-size:34px;line-height:1.2;">{dot}</span>'
                f'<span class="ink-t fw5" style="font-size:29px;line-height:1.4;"><span class="fw8">{r(name)}</span> {r(text)}</span></div>')
    rules = ''.join(f'<span class="chip" style="background:var(--bg-2);color:var(--c5);font-size:23px;padding:9px 18px;">{r(t)}</span>'
                    for t in ["💾 מגבים מה שאי אפשר לשחזר", "🧪 מנסים קודם על עותק", "✍️ ״טיוטה בלבד״ = הנחיה, לא נעילה"])
    control = (f'<div class="glass fx col" style="flex:1.05;min-width:0;padding:30px 36px;gap:30px;border-top:7px solid var(--c5);">'
               f'<span class="fw8" style="font-size:38px;color:var(--c5);">🔐 אתם מחליטים מה מותר</span>'
               + mode("🟢", "Manual:", "Claude שואל לפני פעולות, ואתם מאשרים כל אחת. בסדנה עובדים כך.")
               + mode("🟡", "Auto:", "ממשיך לבד עם בדיקות בטיחות אוטומטיות. נפרס כברירת מחדל ברוב התוכניות.")
               + mode("🔴", "מחיקה קבועה:", "כברירת מחדל שואל בתיקיות מקומיות מחוברות. לא חל על Computer use.")
               + f'<div class="fx wrap" style="gap:10px;margin-top:auto;">{rules}</div></div>')
    return head("סדר ובטיחות", f'כל פרויקט מקבל {acc("תיקייה משלו")}') + stage(row(folder, control)) + \
        take('Claude מכין, אתם שולחים. <span class="hi">מאצילים את העבודה, לא את שיקול הדעת</span>.')

PRACTICE = """עבוד רק עם שלושת קובצי התרגול שצירפתי. אל תשתמש במייל, בדרייב או באינטרנט.
תחילה רשום אילו קבצים אתה מצליח לקרוא, הצע תוכנית קצרה ועצור עד שאאשר.
אל תשנה, תזיז או תמחק קבצים ואל תשלח דבר."""

PRACTICE2 = """עכשיו הכן כאן בשיחה טבלת החלטות: החלטה | אחראי | מועד | מקור | מה דורש בירור.
לכל שורה ציין שם קובץ ומיקום אם אפשר. אם יש סתירה, הצג את שתי הגרסאות ואת המקורות.
אם פרט חסר, כתוב ״לא צוין״. בסוף נסח שתי שאלות שצריך להחזיר לצוות."""

def practice_slide():
    steps = [("שלושה קבצי תרגול", "שני סיכומי ישיבה עם מועדים סותרים, וטבלת משימות בלי אחראי. נתונים מדומים."), ("הודעה 1: תוכנית ועצירה", "מבקשים במפורש לעצור. לא מניחים שיעצור לבד."),
             ("הודעה 2: טבלת החלטות", "עם מקור לכל שורה, ושתי הגרסאות כשיש סתירה."), ("בודקים מול המקור", "האם Claude זיהה את הסתירה ואת החוסר?")]
    st = ''.join(f'<div class="fx" style="gap:18px;align-items:flex-start;"><span class="numchip" style="background:var(--c{c});width:50px;height:50px;font-size:26px;">{i}</span>'
                 f'<div class="fx col" style="gap:4px;"><span class="ink-t fw8" style="font-size:31px;">{r(t)}</span><span class="muted fw5" style="font-size:26px;line-height:1.4;">{r(x)}</span></div></div>'
                 for i, ((t, x), c) in enumerate(zip(steps, [1, 3, 5, 2]), 1))
    left = f'<div class="glass fx col" style="flex:.9;min-width:0;padding:32px 38px;gap:26px;justify-content:center;border-top:7px solid var(--c3);">{st}</div>'
    box = lambda lbl, t: prompt_box(lbl, t, 23).replace("padding:36px 52px;gap:30px;", "padding:22px 40px;gap:14px;", 1)
    col = f'<div class="fx col" style="flex:1.25;min-width:0;gap:18px;min-height:0;">{box("הודעה 1", PRACTICE)}{box("הודעה 2", PRACTICE2)}</div>'
    return PRINT_CSS + head("תרגול ראשון · מסיכומי ישיבות לטבלת החלטות", f'תרגול שמלמד גם {acc("לזהות טעות")}') + stage(row(left, col)) + \
        take('המטרה: <span class="hi">לזהות את הסתירה והחוסר</span>, לא רק להפיק טבלה נאה.')

def projects_slide():
    steps = [("פותחים Project ומגדירים מטרה", "למשל ״גיוס שותפויות וקרנות״, עם הנחיות רק לפרויקט הזה."), ("מעלים מסמכי ליבה", "דפי עמדה, נתוני אימפקט ובקשות מענקים מוצלחות."),
             ("משתפים, אם מתאים", "בפרויקט קלאסי ב-Team/Enterprise. השיחות שלכם נשארות פרטיות.")]
    st = ''.join(f'<div class="fx" style="gap:18px;align-items:flex-start;"><span class="numchip" style="background:var(--c{c});width:50px;height:50px;font-size:26px;">{i}</span>'
                 f'<div class="fx col" style="gap:4px;"><span class="ink-t fw8" style="font-size:32px;">{r(t)}</span><span class="muted fw5" style="font-size:26px;line-height:1.4;">{r(x)}</span></div></div>'
                 for i, ((t, x), c) in enumerate(zip(steps, [1, 3, 5]), 1))
    left = f'<div class="glass fx col" style="flex:1;min-width:0;padding:34px 40px;gap:34px;justify-content:center;border-top:7px solid var(--c1);">{st}</div>'
    items = [("📋", "הוראות", "רק לפרויקט הזה", None), ("📁", "תיקיות וקישורים", "ההקשר ש-Claude חוזר אליו", None),
             ("🧠", "זיכרון", "עשוי להישמר מהשיחות, גם מחוץ לפרויקט", None), ("✅", "מסמך ״החלטות מאושרות״", "מה שהצוות הסכים עליו", "מקור האמת")]
    it = ''.join(f'<div class="fx ac" style="gap:18px;"><span style="font-size:44px;line-height:1;">{ic}</span>'
                 f'<div class="fx col" style="flex:1;gap:2px;"><span class="ink-t fw8" style="font-size:30px;">{r(t)}</span><span class="muted fw5" style="font-size:25px;">{r(x)}</span></div>'
                 + (f'<span class="chip" style="background:var(--c1);color:#fff;font-size:21px;">{r(b)}</span>' if b else '') + '</div>' for ic, t, x, b in items)
    right = (f'<div class="glass fx col" style="flex:1;min-width:0;padding:34px 40px;gap:22px;justify-content:center;border-top:7px solid var(--c5);">'
             f'<span class="fw8" style="font-size:34px;color:var(--c5);">🧩 מה יש בתוך פרויקט</span>{it}</div>')
    return head("עבודת צוות", f'Projects: {acc("מסמכי ליבה והנחיות")} לתחום אחד') + stage(row(left, right)) + \
        take('לא כל שיחה הופכת לידע צוותי. <span class="hi">החלטה חשובה שומרים במסמך מוסכם</span>.')

SCHED = """בכל יום חמישי בשעה 15:00 לפי שעון ישראל, הכן טיוטת סיכום שבועי בשיחה בלבד.
השתמש רק במסמכי הסיכום המאושרים שבחרתי. הצג החלטות, משימות פתוחות וחוסרים עם מקור.
אם אין גישה למקור, ציין זאת. אל תשלח, תשתף או תעדכן מסמכים.
לפני הפעלת התזמון הצג את המקורות, ההוראות ומועד הריצה הבא לאישורי."""

def scheduled_slide():
    steps = [("מריצים פעם אחת", "ומוודאים שהתוצאה טובה."), ("מתארים בשיחה מתי לחזור", "שעתי, יומי, שבועי, ימי חול או ידני. יום ושעה בשעון ישראל."),
             ("בודקים ומאשרים Schedule", "עוקבים אחרי הריצות ב-Scheduled בסרגל הצד.")]
    st = ''.join(f'<div class="fx" style="gap:18px;align-items:flex-start;"><span class="numchip" style="background:var(--c{c});width:50px;height:50px;font-size:26px;">{i}</span>'
                 f'<div class="fx col" style="gap:4px;"><span class="ink-t fw8" style="font-size:31px;">{"<span dir=ltr>/schedule</span>".join(r(p) for p in t.split("/schedule"))}</span><span class="muted fw5" style="font-size:26px;line-height:1.4;">{r(x)}</span></div></div>'
                 for i, ((t, x), c) in enumerate(zip(steps, [1, 3, 5]), 1))
    how = (f'<div class="glass fx col" style="flex:1;min-width:0;padding:30px 38px;gap:26px;justify-content:center;border-top:7px solid var(--c1);">'
           f'<span class="fw8" style="font-size:34px;color:var(--c1);">🕘 הדרך הטבעית</span>{st}</div>')
    ide = prompt_box("דוגמה לתזמון", SCHED, 26).replace("padding:36px 52px;gap:30px;", "padding:24px 40px;gap:16px;", 1).replace("flex:1;", "flex:1.15;", 1)
    def note(icon, t):
        return (f'<div class="glass fx ac" style="flex:1;min-width:0;gap:16px;padding:16px 24px;"><span style="font-size:40px;line-height:1;">{icon}</span>'
                f'<span class="ink-t fw6" style="font-size:24px;line-height:1.35;">{r(t)}</span></div>')
    notes = (f'<div class="fx" style="gap:20px;flex:none;">{note("☁️", "בענן: קונקטורים וקבצים שנשמרו בחשבון")}'
             f'{note("🖥️", "עם תיקייה מקומית: מחשב ער ו-Desktop פתוח")}{note("✍️", "בהתחלה מתזמנים טיוטות, לא שליחה")}</div>')
    return PRINT_CSS + head("Cowork · משימות מתוזמנות", f'שהעבודה תרוץ {acc("בלי שתבקשו")}') + \
        stage(f'<div class="fx col" style="flex:1;gap:20px;min-height:0;">{row(how, ide)}{notes}</div>') + \
        take('קודם <span class="hi">מוודאים שהמשימה עובדת</span> ידנית, ורק אז מתזמנים.')

def layers_slide():
    items = [("🪪", "Instructions", "איך לענות לי", "כל שיחה מתחילה עם התפקיד והסגנון שלכם", 1, "✓ ראינו"),
             ("📁", "Projects", "על מה עובדים", "מסמכי הליבה וההנחיות של תחום אחד", 3, "✓ ראינו"),
             ("🍳", "Skills", "איך מבצעים תהליך", "משימה מוכרת רצה לפי הצעדים והתבניות שלכם", 5, "הבא"),
             ("🧩", "Plugins", "אילו כלים ותהליכים מגיעים יחד", "חבילה של סקילים וחיבורים לתפקיד, בהתקנה אחת", 2, "בהמשך")]
    cards = []
    for ic, t, learns, unlocks, c, st in items:
        done = st.startswith("✓")
        chip = (f'<span class="chip" style="background:{"var(--c1)" if done else "#fff"};color:{"#fff" if done else "var(--c5)"};{"" if done else "border:2px solid var(--c4);"}font-size:22px;">{r(st)}</span>')
        cards.append(f'<div class="glass fx col" style="flex:1;min-width:0;padding:30px 30px;gap:14px;border-top:7px solid var(--c{c});">'
                     f'<div class="fx ac jb"><span style="font-size:64px;line-height:1;">{ic}</span>{chip}</div>'
                     f'<span class="fw8" style="font-size:42px;color:var(--c{c});" dir="ltr">{t}</span>'
                     f'<span class="muted fw7" style="font-size:26px;margin-top:14px;">מה זה מגדיר</span>'
                     f'<span class="ink-t fw6" style="font-size:32px;line-height:1.35;">{r(learns)}</span>'
                     f'<span class="muted fw7" style="font-size:26px;margin-top:14px;">וזה פותח</span>'
                     f'<span class="ink-t fw6" style="font-size:32px;line-height:1.35;">{r(unlocks)}</span></div>')
    return head("המפה", f'ארבע דרכים לחסוך {acc("הסברים חוזרים")}') + stage(row(*cards, gap=22)) + \
        take('Memory הוא מה שעשוי להישמר מהשיחות. <span class="hi">מקור אמת הוא מסמך שאישרנו</span>.')

def about_slide():
    import base64
    b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
    def avatar(f, c, alt):
        return (f'<img src="data:image/jpeg;base64,{b64(f)}" alt="{alt}" style="width:200px;height:200px;border-radius:50%;object-fit:cover;'
                f'border:6px solid var(--c{c});flex-shrink:0;">')
    def person(f, c, alt, title, text, flex):
        return (f'<div class="glass fx ac" style="flex:{flex};min-width:0;padding:30px 38px;gap:34px;border-top:7px solid var(--c{c});">{avatar(f, c, alt)}'
                f'<div class="fx col" style="gap:12px;min-width:0;"><span class="fw8" style="font-size:40px;line-height:1.2;color:var(--c{c});">{r(title)}</span>'
                f'<span class="ink-t fw5" style="font-size:30px;line-height:1.42;">{text}</span></div></div>')
    em = lambda t: f'<span class="fw8" style="color:var(--c1);">{r(t)}</span>'
    top = (f'<div class="fx" style="flex:1.25;gap:26px;min-height:0;">'
           + person('assets/about_amit.jpg', 5, 'עמית רוזן', 'עמית רוזן, AI Solution Architect',
                    r('בן 37, קריית אונו, נשוי ואב לשניים. עובד בקשת. בונה מערכות AI ביום-יום ומתרגם טכנולוגיה מורכבת לשפה פשוטה.'), 1)
           + person('assets/about_journey.jpg', 3, 'עמית בתקופת הטיפולים', 'גם אני עברתי את המסע הזה',
                    r('ב-2018 גיליתי שאני חולה: שנה וחצי, 8 ניתוחים ו-4 סבבי כימו. את הלפטופ לקחתי לכל מקום, והמשכתי לעבוד וליצור גם בתוך הכימו. ') + em('זה היה העוגן שלי.'), 1.15)
           + '</div>')
    def small(icon, title, text, c):
        return (f'<div class="glass fx ac" style="flex:1;min-width:0;padding:24px 38px;gap:26px;border-top:7px solid var(--c{c});">'
                f'<span style="font-size:72px;line-height:1;">{icon}</span><div class="fx col" style="gap:8px;min-width:0;">'
                f'<span class="fw8" style="font-size:34px;color:var(--c{c});">{r(title)}</span>'
                f'<span class="ink-t fw5" style="font-size:26px;line-height:1.4;">{r(text)}</span></div></div>')
    bottom = (f'<div class="fx" style="flex:.8;gap:26px;min-height:0;">'
              + small('💡', 'מה שעזר לי, יכול לעזור גם לכם', 'לא ללמד מדעי המחשב, אלא לתת כלים פשוטים שמעוררים סקרנות ומחזקים תחושת מסוגלות.', 1)
              + small('🤝', 'זו שיחה, לא הרצאה', 'תעצרו אותי, תשאלו, תשתפו. כל אחד מכם נמצא במקום אחר, ואני כאן בשביל כולכם.', 5) + '</div>')
    return head("🙋 קצת עליי", f'מי אני, ו{acc("למה אני כאן")}') + stage(f'<div class="fx col" style="flex:1;gap:24px;min-height:0;">{top}{bottom}</div>')

def badgood_slide():
    hi = lambda t: f'<span style="color:var(--highlight);font-weight:800;">{r(t)}</span>'
    bad = (f'<div class="glass fx col" style="flex:1;min-width:0;padding:40px 44px;gap:30px;justify-content:center;border-top:7px solid var(--c6);">'
           f'{tag("✗ פרומפט עמום", False)}{quote(r("״תכתוב לי פוסט לקהילה על מפגש זכויות חדש.״"), 34)}'
           f'<p class="muted fw6" style="font-size:30px;margin:0;">← טקסט גנרי, רשמי, ומנותק מהשפה של חלאסרטן.</p></div>')
    good_q = ('״' + hi("אני מנהל/ת הקהילה בחלאסרטן (צעירים חולי סרטן 18-44).") + ' ' + hi("כתוב בעברית ישירה ובגובה העיניים, בלי קלישאות.") + ' '
              + r("נסח פוסט שמזמין למפגש מיצוי זכויות ביום ג׳, עם 3 סיבות למה שווה להגיע.") + '״')
    good = (f'<div class="glass fx col" style="flex:1.35;min-width:0;padding:40px 44px;gap:30px;justify-content:center;border-top:7px solid var(--c1);">'
            f'{tag("✓ פרומפט מלא", True)}{quote(good_q, 32)}'
            f'<p class="ink-t fw6" style="font-size:30px;margin:0;">← מדויק בול. אבל את <span style="color:var(--c1);font-weight:800;">החלק המודגש</span> מקלידים בכל פעם מחדש.</p></div>')
    return head("למה הניסוח משנה הכל", f'אותה בקשה, {acc("שתי תוצאות")}') + stage(row(bad, good)) + \
        take('את החלק הקבוע כותבים <span class="hi">פעם אחת</span>, ב-<span dir="ltr">Instructions for Claude</span>.')

def interview_slide():
    steps = [("מדביקים את הפרומפט", "כפתור ההעתקה כאן משמאל."), ("עונים על 10 שאלות", "תפקיד, קהל, סגנון, ומה מעצבן אתכם בתשובות AI."),
             ("בודקים ושומרים", "מסירים מידע אישי ומדביקים ב-Settings > Your Claude > Instructions for Claude")]
    st = ''.join(f'<div class="fx" style="gap:20px;align-items:flex-start;"><span class="numchip" style="background:var(--c{c});">{i}</span>'
                 f'<div class="fx col" style="gap:6px;"><span class="ink-t fw8" style="font-size:31px;">{r(t)}</span><span class="muted fw5" style="font-size:25px;line-height:1.4;">{r(x)}</span></div></div>'
                 for i, ((t, x), c) in enumerate(zip(steps, [1, 3, 5]), 1))
    left = f'<div class="glass fx col" style="flex:.8;min-width:0;padding:36px 38px;gap:34px;justify-content:center;border-top:7px solid var(--c3);">{st}</div>'
    return PRINT_CSS + head("תרגול: הראיון ההפוך", f'עכשיו נלמד את Claude {acc("להכיר אותנו")}', "דייקנו את הפרומפט. עכשיו נותנים ל-Claude לראיין אתכם, פעם אחת.") + \
        stage(row(left, prompt_box("פרומפט הראיון ההפוך", REVERSE, 29).replace('flex:1;', 'flex:1.25;', 1))) + \
        take('מכאן <span class="hi">לא צריך לכתוב מחדש</span> את אותן העדפות.')

def folders_slide():
    files = ["final_v2_new(1).docx", "מצגת חדשה (3).pptx", "סיכום-סופי-באמת.docx", "IMG_4471.jpg", "תקציב (עותק).xlsx"]
    fchips = ''.join(f'<span class="chip" style="background:#fff;border:2px dashed var(--c6);color:var(--muted);font-size:24px;font-weight:600;" dir="ltr">📄 {html.escape(f)}</span>' for f in files)
    bad = (f'<div class="glass fx col" style="flex:1;min-width:0;padding:34px 40px;gap:22px;border-top:7px solid var(--c6);">'
           f'{tag("✗ תיקיית הורדות כאוטית", False)}<div class="fx wrap" style="gap:12px;">{fchips}</div>'
           f'<p class="muted fw6" style="font-size:26px;line-height:1.45;margin:0;margin-top:auto;">Claude סורק קבצים לא קשורים, ואחרי שבועיים אף אחד לא זוכר איפה התוצר.</p></div>')
    tree = ("📁 Halasartan-Projects/\n  └─ 📁 2026-11-Donors-Event/\n       ├─ 📁 01-Raw-Materials/\n       ├─ 📁 02-Outputs/\n       └─ 📄 CLAUDE.md")
    legend = [("01-Raw-Materials", "מסמכי מקור ונתונים"), ("02-Outputs", "מצגות, דוחות ותוצרים"), ("CLAUDE.md", "הנחיות הפרויקט")]
    lg = ''.join(f'<div class="fx ac" style="gap:14px;font-size:25px;"><span class="dot" style="background:var(--c{c});"></span><span class="ink-t fw8" dir="ltr">{a}</span><span class="muted fw5">{r(b)}</span></div>'
                 for (a, b), c in zip(legend, [1, 3, 5]))
    good = (f'<div class="glass fx col" style="flex:1.2;min-width:0;padding:34px 40px;gap:22px;border-top:7px solid var(--c1);">'
            f'{tag("✓ תיקייה ברורה לכל פרויקט", True)}'
            f'<pre dir="ltr" style="margin:0;background:var(--ink);color:var(--on-dark);border-radius:14px;padding:22px 28px;font-size:26px;line-height:1.5;font-family:ui-monospace,Menlo,Consolas,monospace;text-align:left;">{html.escape(tree)}</pre>'
            f'<div class="fx col" style="gap:10px;">{lg}</div></div>')
    return head("סדר וארגון", f'כל פרויקט מקבל {acc("תיקייה משלו")}') + stage(row(bad, good)) + \
        take('לפני משימה חדשה ב-Claude, <span class="hi">פותחים לה תיקייה עם שם ברור</span>.')

def handson_slide():
    pts = ["קודם: מצגת רגילה ב-Claude Slides, עם ייצוא ל-PPTX או PDF.", "ואז: מה נרצה שיישמר בכל מצגת הנהלה?", "הסקיל מוסיף מיתוג, עברית, תבנית החלטות, מקורות ובדיקות."]
    p = ''.join(f'<div class="fx" style="gap:16px;align-items:baseline;"><span class="bullet" style="background:var(--c{c});width:14px;height:14px;"></span>'
                f'<span class="ink-t fw6" style="font-size:28px;line-height:1.4;">{r(t)}</span></div>' for t, c in zip(pts, [1, 3, 5]))
    left = (f'<div class="glass fx col" style="flex:.8;min-width:0;padding:36px 38px;gap:26px;border-top:7px solid var(--c3);">'
            f'<span class="fw8" style="font-size:34px;color:var(--c3);">🎨 למה סקיל ולא רק Slides</span>{p}'
            f'<span class="chip" style="margin-top:auto;background:var(--bg-2);color:var(--c5);font-size:22px;">בונוס: Claude Design, מתוך השיחה</span></div>')
    return PRINT_CSS + head("תרגול משותף", f'בונים יחד: {acc("סקיל מצגות")} של חלאסרטן') + \
        stage(row(left, prompt_box("פרומפט: סקיל המצגות של חלאסרטן", SKILL_PROMPT, 22).replace("padding:36px 52px;gap:30px;", "padding:22px 36px;gap:12px;", 1).replace('flex:1;', 'flex:1.6;', 1))) + \
        take('ב-HTML מבקשים נכסים מוטמעים, ו<span class="hi">בודקים תצוגה מקדימה</span> לפני שמירה ל-PDF.')

def usecases_slide():
    ex = [("💰", "גיוס", "Project + סקיל מצגות לתורמים", 1), ("📋", "זכויות", "משווים שני מקורות רשמיים ומעבירים לאישור מקצועי", 3), ("🗓️", "ישיבות", "Cowork + דשבורד משימות", 5)]
    exs = ''.join(f'<div class="glass fx ac" style="flex:1;gap:22px;padding:22px 30px;border-inline-start:7px solid var(--c{c});">'
                  f'<span style="font-size:46px;">{i}</span><div class="fx col" style="gap:4px;"><span class="fw8" style="font-size:30px;color:var(--c{c});">{r(t)}</span>'
                  f'<span class="ink-t fw5" style="font-size:28px;">{r(x)}</span></div></div>' for i, t, x, c in ex)
    qs = ["מה התוצר?", "מה המקור המותר?", "מה חייב אימות?", "מי מאשר?"]
    q = ''.join(f'<div class="fx ac" style="gap:20px;"><span class="numchip" style="background:var(--c{c});">{i}</span><span class="fw6" style="font-size:29px;color:var(--on-dark);line-height:1.35;">{r(t)}</span></div>'
                for i, (t, c) in enumerate(zip(qs, [1, 2, 3, 4]), 1))
    right = (f'<div class="inkcard fx col" style="flex:1.2;min-width:0;padding:36px 42px;gap:26px;justify-content:center;">'
             f'<span class="fw8" style="font-size:34px;color:var(--highlight);">🧭 תבנית פיצוח</span>{q}</div>')
    left = f'<div class="fx col" style="flex:1;min-width:0;gap:20px;">{exs}</div>'
    return head("שולחן עגול", f'מפצחים יחד {acc("משימה אמיתית")} שלכם') + stage(row(left, right)) + \
        take('בוחרים <span class="hi">מקרה אחד משותף</span>, וכל אחד משלים את התבנית.')

# ---------- slides ----------
S = []
S.append({"type": "cover", "mode": "dark", "eyebrow": "סדנת המשך · הנהלת חלאסרטן",
          "title": "להפוך את Claude\n*לשותף עבודה* שמכיר אתכם",
          "subtitle": "מלהסביר בכל פעם מחדש, לסביבת עבודה עם הנחיות, פרויקטים וסקילים שחוסכים חזרות.",
          "notes": "ברוכים הבאים לסדנת ההמשך של הנהלת חלאסרטן! במפגש הקודם טעמנו מהעולם של AI, והיום אנחנו עולים קומה.\n\nנתחיל מלהבין איך המודל קורא טוקנים ופרומפטים, ונראה איך מתוך ההבנה הזו בונים לקלוד העדפות שמגדירים ומידע ש-Claude יכול לזכור, פרויקטים וסקילים שחוסכים הסברים חוזרים."})
S.append({"type": "raw", "html": about_slide(),
          "notes": "קצת עליי. עמית רוזן, AI Solution Architect: בונה מערכות AI ביום-יום ומתרגם טכנולוגיה מורכבת לשפה פשוטה.\n\nגם אני עברתי את המסע הזה. ב-2018 גיליתי שאני חולה, ועברתי שנה וחצי של 8 ניתוחים ו-4 סבבי כימו. את הלפטופ לקחתי לכל מקום, והמשכתי לעבוד, ליצור ולהיות עסוק גם בתוך הכימו. זה היה העוגן שלי בתוך כל הבלגן.\n\nמה שעזר לי יכול לעזור גם לכם: אנחנו לא כאן ללמד מדעי המחשב, אלא לתת כלים פשוטים שמעוררים סקרנות ומחזקים תחושת מסוגלות.\n\nזו שיחה, לא הרצאה: לעצור, לשאול ולשתף."})
S.append({"type": "raw", "html": agenda_slide(),
          "notes": "סדר היום בקצרה. חלוקת זמנים מוצעת לשעתיים:\n\nהיכרות וסדר יום (שקפים 2-3): 5 דקות.\nאיך Claude חושב, ראיון הפוך ודוגמאות (4-9): 25 דקות.\nאיפה עובדים, תיקייה ובטיחות + תרגול ראשון ב-Cowork (10-14): 35 דקות.\nזיכרון וצוות: Projects, משימות מתוזמנות וארבע שכבות (15-17): 15 דקות.\nיכולות: סקילים, תרגול סקיל מצגות, קונקטורים, פלאגינים ו-Chrome (18-24): 30 דקות.\nשולחן עגול וסיכום (25-26): 10 דקות.\n\nלהדגיש: ארבעה תרגולים, לא הרצאה.\n\nלפני המפגש: מי שיתרגל על תיקייה מקומית צריך Claude Desktop מעודכן ותוכנית בתשלום. למי שעובד בדפדפן מספקים שלושה קבצי תרגול להעלאה. לא מתנים את כל המפגש בהתקנה.\n\nהשאלה המארגנת של היום: לא ״באיזה מצב פותחים את Claude?״ אלא ״מה אני רוצה לקבל, לאיזה מידע הוא זקוק, ומה נשאר באחריותי?״"})
S.append({"type": "raw", "html": llm_slide(),
          "notes": "LLM = Large Language Model: מודל שפה גדול שקרא המון טקסט ולמד לזהות מה בדרך כלל בא אחרי מה. ChatGPT, Claude ו-Gemini הם עוזרים שמבוססים על מודלי שפה: אותו רעיון בסיסי, כל אחד בנוי קצת אחרת.\n\nזה לא מוח אנושי. מודל השפה מחשב אילו טוקנים יכולים לבוא עכשיו ובאיזו הסתברות, בוחר המשך, מוסיף אותו וחוזר על התהליך. הוא לא תמיד בוחר את הכי סביר. לכן ככל שנדבר איתו ברור יותר, נקבל תוצאה טובה יותר.\n\nדוגמה: \"החתול ישב על ה___\". המודל נותן הסתברות לכל המשך אפשרי ובוחר. המספרים להמחשה בלבד.\n\nומה בדיוק הוא מוסיף? טוקנים: לפעמים מילה שלמה, לפעמים חלק ממילה, אות או רווח. זה המעבר לשקף הבא."})
S.append({"type": "raw", "html": tokens_slide2(),
          "notes": "כמו שלמדנו במפגש 2: מודל שפה מנבא את הטוקן הבא על סמך הטוקנים שכבר נמצאים בחלון ההקשר שלו.\n\nטוקן הוא אבן הבניין הקטנה ביותר שהמודל מעבד. המסר: אותן 5 מילים יכולות להתפרק להרבה יותר מ-5 טוקנים. החלוקה תלויה בטקסט ובמודל. הרווחים נספרים גם הם.\n\nחשוב: הפירוק על השקף הוא אומדן מכלי חיצוני (Lunary), לא מדידה ב-Claude. אין יחס קבוע בין עברית לאנגלית, ומחיר המנוי לא משתנה לפי שפה.\n\nגם הפרומפט וגם התשובה הם רצף של טוקנים. הם ממלאים את חלון ההקשר, והמכסה מושפעת מאורך השיחה, מהמודל ומהכלים."})
S.append({"type": "raw", "html": context_slide(),
          "notes": "חלון ההקשר הוא שולחן העבודה של השיחה: כל מה שאנחנו שולחים (הודעות, מסמכים, תמונות) וכל התשובות של Claude.\n\nבצילום המסך: מד ה-Context. בדוגמה הזו 335.2K מתוך 1M, כ-34%. זו לא יתרת המנוי. בתוכניות בתשלום מתועדים גדלים של 200K, 500K ו-1M לפי מודל ומוצר, וחלק מהחלון שמור לתשובה. כשביצוע קוד פעיל, Claude עשוי לסכם חלקים מוקדמים בשיחה כדי להמשיך.\n\nמי ששמע את המונח הטכני: זה נקרא חלון הקשר (Context Window). כמו שולחן עבודה: ככל שהוא עמוס בנושאים שונים, Claude פחות ממוקד.\n\nהמלצה (לא דרישה): נושא חדש ולא קשור? פותחים שיחה חדשה.\n\nמעבר לשקף הבא: איך מדייקים את מה שאנחנו כותבים, כלומר הפרומפט."})
S.append({"type": "raw", "html": prompt_merged_slide(),
          "notes": "פרומפט = ההוראות שאנחנו נותנים ל-AI: הטקסט שאנחנו כותבים לו. שאלה, בקשה, הוראה, הקשר, הכל פרומפט.\n\nאיך זה קשור למה שראינו: הפרומפט מתפרק לטוקנים, ומודל השפה מנבא מהם את ההמשך. לכן כל מילה בפרומפט מכוונת את התשובה.\n\nפרומפט טוב = תקשורת טובה. זה לא קסם טכני, זה בדיוק כמו לתת הנחיה לעובד חדש: ככל שנהיה ברורים ומכוונים יותר, נקבל תוצאה טובה יותר.\n\nלהשוות את שתי הדוגמאות: העמום נותן טקסט גנרי; המלא נותן ל-Claude הקשר מדויק (מי כותב, למי, באיזה טון ומה המשימה), ולכן התוצאה מדויקת.\n\n5 המרכיבים: תפקיד, הקשר, הוראה, נתוני קלט, פורמט וטון. שלושה מהם (תפקיד, הקשר, סגנון) לרוב לא משתנים אצלכם. שימו לב לסוף הדוגמה הטובה: ״השתמש רק בפרטי ההזמנה, ואם חסר משהו שאל אותי״. כך Claude לא ממציא תאריך או תוכנית אירוע. בשקף הבא נראה איך גורמים ל-Claude להכיר אותנו, כדי שלא נצטרך לכתוב אותם כל פעם."})
S.append({"type": "raw", "html": interview_slide(),
          "notes": "המעבר: אחרי שהבנו איך לדייק את הפרומפטים שאנחנו כותבים, נבין איך גורמים ל-Claude להכיר אותנו, כדי שההקשר הבסיסי יהיה שם בכל שיחה.\n\nבמקום לשבור את הראש מול דף לבן, מבקשים מ-Claude לשאול 10 שאלות ולהרכיב בעצמו את ה-Instructions. כל אחד לוחץ העתקה, מדביק ועונה. בסוף עוברים על הסיכום, מסירים מידע אישי, ומדביקים ב-Settings > Your Claude > Instructions for Claude. בפריסה קודמת של ההגדרות: Settings > Account. בממשק המאוחד, Global instructions של Cowork שולבו בהנחיות האלה.\n\nבשקף הבא: דוגמאות למה שאמור לצאת."})
S[-1]["notes"] += "\n\nמה כותבים ב-Instructions: מי אתם ומה אתם עושים; ראשי תיבות וקיצורים שאתם משתמשים בהם (כדי ש-Claude לא ישאל מה זה 'דוח הרבעון'); ואיך אתם אוהבים לקבל תוצרים (פורמט, אורך, טון). לא צריך לגמור ביום הראשון: כל תיקון שאתם חוזרים עליו, כמו 'פתח בשורה התחתונה', הוא מועמד להוראה קבועה."
S.append({"type": "raw", "html": roles_slide(),
          "notes": "אחרי שכל אחד הריץ את הראיון: כך נראה בלוק מוכן לשלושה תפקידים בהנהלה (ניהול קהילה, גיוס משאבים, מנכ\"לות וכספים).\n\nלהשוות למה שקיבלתם: האם יש תפקיד, הקשר וסגנון? מי שלא סיים יכול להעתיק את הבלוק של התפקיד שלו כנקודת פתיחה ולערוך.\n\nמה זה נותן: שפה ישירה ולא מתנשאת בלי לבקש כל פעם; בגיוס, מקור לכל נתון; בכספים, שורה תחתונה, טבלאות והפרדה בין חישוב לנתון מהמסמך.\n\nלא מכניסים להנחיות כלליות שמות מטופלים, חברי קהילה או תורמים."})
S.append({"type": "raw", "html": icards_slide("איפה עובדים", f'שיחה אחת, {acc("שלוש דרכים לעבוד")}', None, [
    icard("💬", "מתייעצים", "״מה חסר בהצעה לקרן?״ סיעור מוחות, חידוד מסרים והתייעצות מהירה.", 6, foot("התשובה היא השיחה", 6)),
    icard("🤝", "מאצילים באותה שיחה", "״השווה בין ההצעה לדרישות הקרן והכן טבלת פערים.״ Claude מתכנן, מבצע ומחזיר קובץ.", 1, foot("אותה שיחה, בלי להחליף מצב", 1),
          style="flex:1.3;box-shadow:0 0 0 4px var(--c1),0 18px 48px rgba(194,24,91,.22);").replace(
          '<span style="font-size:76px;line-height:1;">🤝</span>',
          '<div class="fx ac jb"><span style="font-size:76px;line-height:1;">🤝</span><span class="chip" style="background:var(--c1);color:#fff;font-size:24px;">⭐ כאן עובדים היום</span></div>', 1),
    icard("⚡", "Claude Code", "כשמפתחים ומתחזקים תוכנה. לשונית נפרדת.", 5, foot("מצגות וקבצים לא דורשים Code", 5))],
    '<span class="hi">לא מחליפים מצב</span> כדי לעבור משאלה לתוצר.'),
          "notes": "בממשק המאוחד Chat ו-Cowork הם שיחה אחת: מבקשים מה שצריך, ו-Claude מחליט אם לענות או לבצע משימה ולהחזיר קובץ. אותה שיחה יכולה להתחיל בהתייעצות (מה חסר בהצעה לקרן?) ולהמשיך בהאצלה (השווה לדרישות הקרן והכן טבלת פערים).\n\nאם בחשבון עדיין רואים Chat ו-Cowork בנפרד (הפריסה הדרגתית, וב-Team/Enterprise תלויה במנהל): לבחור Cowork לתרגיל התיקייה. Claude Code נשאר לשונית נפרדת לפיתוח תוכנה, אבל יצירת מצגות וקבצים אינה בלעדית לו.\n\n[הערות קודמות, לרקע:] \n\nבשביל גישה לתיקייה מקומית צריך Claude Desktop פתוח ותוכנית בתשלום. מהאינטרנט או מהטלפון עובדים עם קבצים שמעלים ועם קונקטורים.\n\nדוגמה להאצלה: \"עבור על כל הקבלות בתיקייה והפק טבלת סיכום\"."})
S.append({"type": "table", "eyebrow": "בחירת המודל", "title": "Haiku, Sonnet, Opus או Fable: *מודל לפי משימה*",
          "columns": ["מודל", "האופי", "נקודת פתיחה לניסוי"],
          "rows": [["⚡ Haiku", "המהיר", "מיון וחילוץ שדות מהרבה מסמכים דומים"],
                   ["*🎯 Sonnet*", "*סוס העבודה*", "*ניסוח וסינתזה שוטפת*"],
                   ["🧠 Opus", "המנתח", "ניתוח מורכב של סתירות ותלויות"],
                   ["🔭 Fable", "אם זמין ונדרש", "ניתוח מורכב במיוחד"]],
          "takeaway": "אלה *נקודות פתיחה לניסוי*, לא הבטחה לאיכות או לזמינות.",
          "notes": "אלה נקודות פתיחה לניסוי, לא כלל קבוע: מיון וחילוץ שדות מהרבה מסמכים דומים: Haiku. ניסוח וסינתזה שוטפת: Sonnet. ניתוח מורכב של סתירות ותלויות: Opus. אם זמין בחשבון ונדרש ניתוח מורכב במיוחד: Fable.\n\nבתיעוד הנוכחי מופיעים Haiku 5.5, Sonnet 5.5, Opus 5.5 ו-Fable 5.2. הזמינות תלויה בתוכנית ובארגון.\n\nהמכסה תלויה לא רק במודל, אלא גם ברמת המאמץ, באורך השיחה ובכלים שהמשימה מפעילה.\n\nלא להבטיח בחירת מודל אוטומטית: ניתוב אוטומטי של מודל ומאמץ נמצא בבטא רק בארגוני Enterprise זכאים. ולא לבלבל עם Auto של הרשאות הפעולה (שקף 13)."})
S.append({"type": "raw", "html": cowork_slide(),
          "notes": "אם שמרתם הנחיות אישיות, התפקיד והרקע כבר שם. עכשיו מוסיפים את פרטי המשימה: התוצר, המקורות והדגש.\n\nללחוץ על אפשרויות שונות ולהראות איך הפרומפט משתנה. כל צירוף מסתיים ב: ציין מקור לכל נתון וסמן חוסרים. טיוטה בלבד, ללא שינוי במקור וללא שליחה. כפתור ההעתקה מעתיק גם את המגבלות.\n\nלהדגים גם צירוף בלתי אפשרי, למשל טבלת השוואת תוכניות ותקציב על בסיס תיקיית משובי קהילה בלבד, ולשאול: מה חסר כאן? (אין נתוני תקציב במשובים.)"})
S.append({"type": "raw", "html": folders_safety_slide(),
          "notes": "נותנים גישה רק לחומרים הדרושים. בסדנה בוחרים אישור ידני (Manual) ובודקים גם את הכלים המחוברים. עובדים על עותק ושומרים גיבוי מחוץ לתיקייה. ״טיוטה בלבד״ זו הנחיה, לא נעילת הרשאות. Claude מכין, אנחנו בודקים ושולחים.\n\nתיקייה ייעודית ומצומצמת, ולא Downloads, Desktop או Documents. לתיקייה שבוחרים יש הרשאת קריאה וכתיבה. אבל התיקייה לא מגבילה קונקטורים וכלים אחרים שמחוברים לשיחה.\n\nמצבי ההרשאה (בתיבת ההודעה): Auto נפרס כברירת מחדל ב-Pro, Max, Ultra ו-Team: Claude ממשיך לבד, ובדיקות בטיחות אוטומטיות רצות לפני רוב הפעולות. Manual (ברירת המחדל ב-Enterprise, חוץ מחלונית Cowork ב-Chrome): Claude שואל לפני פעולות ואתם מאשרים כל אחת. יש גם Skip, שלא משתמשים בו בסדנה. הגנת המחיקה: כברירת מחדל Claude שואל לפני מחיקה קבועה בתיקיות מקומיות מחוברות. זה לא חל על Computer use ולא על קבצי העבודה הפנימיים של המשימה.\n\nבמקום CLAUDE.md: הוראות הפרויקט בהגדרות הפרויקט, או קובץ הנחיות שמבקשים מ-Claude במפורש לקרוא.\n\nשלושה הרגלים: מגבים מה שאי אפשר לשחזר (עותק במקום ש-Cowork לא מגיע אליו). מנסים משימה חדשה קודם על עותק. מנסחים במפורש: 'טיוטה בלבד, אל תשלח', 'אל תמחק', 'רק 3 הקבצים האחרונים'.\n\nמתי Cowork לא הכלי הנכון: תהליכים שדורשים תיעוד לביקורת, מידע אישי רגיש מעבר למה שהארגון אישר, ופעולות שלא הייתם משאירים לעמית חכם בלי פיקוח (שליחת מסמך משפטי, הודעה פומבית). Claude יכין, אתם שולחים."})
S.append({"type": "raw", "html": practice_slide(),
          "notes": "הכנה למנחה: שני סיכומי ישיבה עם מועדים סותרים וטבלת משימות שחסר בה אחראי. לא להשתמש בנתוני חברי קהילה. אין צורך בקונקטור כדי לסכם קבצים שכבר נמסרו.\n\nשתי הודעות נפרדות: הראשונה מבקשת תוכנית ועצירה (לא מבטיחים ש-Claude יעצור לבד, מבקשים זאת במפורש), השנייה מבקשת את הטבלה. מטרת הבדיקה היא לזהות את הסתירה והחוסר, לא רק להפיק טבלה נאה.\n\nתוך כדי עבודה רואים את ההתקדמות, ואפשר לעצור ולכוון. לא מחכים לסוף כדי להתחיל מחדש.\n\nבסוף בודקים את התוצר כמו טיוטה ממישהו שאתם סומכים עליו אבל עוד לא מכירים: האם הוא עונה על המטרה? האם העובדות נכונות (לבקש ממנו לציין מאילו מסמכים לקח)? האם משהו נשמע מומצא, כמו תאריך, שם או ציטוט שאי אפשר לאתר? אם התוצאה כמעט נכונה, מבקשים תיקון ולא מתחילים מחדש.\n\nאם יש זמן: לנסח משימה לפי הנוסחה מהשקף הקודם: תוצר, חומרי גלם ודגש. אתם מאצילים את העבודה, לא את שיקול הדעת."})
S.append({"type": "raw", "html": projects_slide(),
          "notes": "פרויקט מרכז מסמכי ליבה והנחיות לתחום אחד. אם יש שיתוף, הצוות עובד מאותם מקורות. החלטה חשובה שומרים במסמך מוסכם.\n\nלהדגים בפרויקט קלאסי, לא בגרסת הבטא: בפרויקט קלאסי ב-Team/Enterprise, ובכפוף למדיניות הארגון, יש Share. הגרסה החדשה של Projects (בטא) פרטית למי שיצר אותה ואי אפשר לשתף אותה. גם בפרויקט משותף, השיחות של כל אחד נשארות פרטיות אלא אם שיתף אותן.\n\nזיכרון: Claude יכול לזכור מידע מהשיחות גם מחוץ לפרויקט, וההגדרה Use account memory משפיעה על ההפרדה בין פרויקט לשאר החשבון. לא כל שיחה הופכת אוטומטית לידע צוותי.\n\nלהדגים עם מסמך ״החלטות מאושרות״ בתוך הפרויקט: זה מקור האמת.\n\nאופציונלי: מ-14 בדצמבר אפשר (בבטא, Pro/Max/Ultra) להעביר שיחה לפרויקט פרטי, למשל את שיחת הראיון ההפוך."})
S.append({"type": "raw", "html": scheduled_slide(),
          "notes": "המסלול: מריצים את המשימה פעם אחת, מתארים בשיחה מתי לחזור עליה (למשל ״בכל חמישי ב-15:00 שעון ישראל״), עוברים על השם, התזמון וההוראות ש-Claude מציע, ולוחצים Schedule. עוקבים ב-Scheduled בסרגל הצד (או claude.ai/scheduled-task). לא בונים על הפקודה /schedule.\n\nבתפריט הידני: שעתי, יומי, שבועי, ימי חול או ידני. קובעים יום ושעה בישראל במפורש, במקום להניח מה נחשב יום עבודה.\n\nאיפה זה רץ: כברירת מחדל בענן, גם כשהמחשב ישן או Desktop סגור, עם הקונקטורים והקבצים שנשמרו בחשבון. אם בוחרים תיקייה מקומית, נדלק Require this computer, והמשימה רצה רק כשהמחשב ער ו-Desktop פתוח. לא להבטיח השלמה אוטומטית אחרי שינה.\n\nכלי שהוגדר Always ask, או שהארגון דורש לו אישור, עלול לעכב ריצה או שהריצה תסתיים בלעדיו.\n\nרעיונות נוספים: סקירת יום שישי, ובריף בוקר לפגישות של היום, כמו הסקיל שנראה בהמשך.\n\nבהתחלה מתזמנים טיוטות לבדיקה, ולא שליחה אוטומטית."})
S.append({"type": "raw", "html": layers_slide(),
          "notes": "זו מפה של מה שראינו ומה שמגיע. ארבע דרכים לחסוך הסברים חוזרים.\n\nInstructions: איך לענות לי.\nProjects: על מה עובדים: מסמכי הליבה וההנחיות של תחום אחד.\nSkills: איך מבצעים תהליך מסוים, לפי הצעדים והתבניות שלכם.\nPlugins: אילו כלים ותהליכים מגיעים יחד: חבילה של סקילים וחיבורים לתפקיד. פלאגין הוא לא אימון של המודל.\n\nושורת הסיום: Memory הוא מה שעשוי להישמר מהשיחות. מקור האמת הוא מסמך שאישרנו.\n\nשתי הראשונות כבר ראינו. הבא: סקילים."})
S.append({"type": "raw", "html": skills_intro_slide(),
          "notes": "מכירים את זה? משימה שחוזרת על עצמה, או שיחה ארוכה שבסוף הגעתם בה לתוצאה מושלמת, ובפעם הבאה מתחילים מאפס.\n\nבמקום להדביק בכל שיחה את אותו פרומפט ארוך, מבקשים מ-Claude בסוף שיחה מוצלחת טיוטת Skill, בלי מידע מהשיחה שאינו חיוני. אחר כך בודקים שהסקיל הותקן ופעיל, ומנסים אותו על קלט חדש.\n\nמתכון שף: קובץ שאורז את המרכיבים (מה Claude מקבל מכם ובאיזה סגנון לכתוב), שלבי ההכנה (מה עושים ובאיזה סדר) ואיך נראית מנה מוצלחת. Claude שולף את המתכון כשהמשימה מתאימה. אותו מתכון עוזר לשמור על סדר ואיכות, אבל טועמים לפני שמגישים.\n\nכלל אצבע אישי (לא דרישת מוצר): פעולה שחוזרת יותר מפעמיים בחודש ראויה לסקיל. את הסיפור המלא (איך בניתי סקיל ומה למדתי) נותנים בנפרד: skills-example.html."})
S.append({"type": "raw", "html": skills_example_slide(),
          "notes": "הסקיל מגדיר איך להכין את התדריך. החיבורים שאישרתם (Gmail, יומן, משימות) מספקים את המידע. אם חסר חיבור, הלוח צריך להציג ״אין גישה״ ולא ״אין משימות״. בהדגמה משתמשים בלוח מדומה.\n\nהדוגמה הכי ויזואלית: סקיל שבניתי לניהול משימות. כותבים משפט אחד, \"תתחיל את היום שלי\", ו-Claude קורא מיילים, בודק את היומן, אוסף משימות פתוחות, ממיין לפי דחיפות ובונה לוח אחד. בערב: \"סיים את היום\" ומקבלים סיכום של מה הספקתי ומה עובר למחר. הנתונים בצילום הם דוגמה.\n\nאם מבטיחים לשתף את הסקיל: להכין מראש קישור שיתוף בדוק ולהקרין אותו."})
S.append({"type": "raw", "html": skill_structure_slide(),
          "notes": "סקיל הוא תיקייה. בליבה נמצא SKILL.md: כותרת YAML עם name ו-description, ואחריה גוף ההוראות. כל חלק נקרא בזמן אחר. זה אותו סקיל תדריך בוקר מהשקף הקודם, בתרגום חופשי.\n\ndescription: כריכת המתכון. שם ותיאור קצר שאומר ל-Claude מתי להשתמש בסקיל.\nbody: המתכון המלא, שלב אחרי שלב.\n\nאיך Claude קורא את זה: בהתחלה הוא רואה מידע מקוצר (שם ותיאור, כמו תוכן עניינים). כשכתבתם \"תתחיל את היום שלי\" או \"סיים את היום\" הוא מזהה התאמה, ויכול לקרוא את ההוראות המלאות.\n\nזוכרים את הטוקנים? כך אפשר להחזיק הרבה סקילים בלי לטעון את כולם במלואם. זה לא ״בלי עלות הקשר״: גם התיאורים תופסים מקום, רק מעט.\n\ndescription טוב = Claude יודע מתי לשלוף. body טוב = התוצאה יוצאת טעימה.\n\nמעבר ל-SKILL.md, הקבצים האחרים אופציונליים: נכסים (לוגו, תבניות, פונטים), דוגמאות (איך נראה תוצר טוב) וסקריפטים (קוד קטן לחלקים שחייבים להיעשות אותו דבר בכל פעם). סקיל המצגות שלנו כולל את כולם. לפני ששולחים סקיל לאחרים, בודקים אותו על בקשה אמיתית ומשווים למה ש-Claude היה עושה בלעדיו."})
S.append({"type": "raw", "html": icards_slide("לא להמציא את הגלגל", f'מתקינים סקיל, או {acc("מוצאים מוכן")}', None, [
    icard("📦", "איך מתקינים?", "מתחילים ב-Plugins. קיבלתם סקיל מאושר כ-ZIP? Add ואז Upload plugin. מפעילים ובודקים בשיחה חדשה.", 1, foot("גרסה קודמת:", 1).replace("</div>", ' <span dir="ltr" style="unicode-bidi:isolate;">Customize &gt; Skills &gt; + &gt; Upload a skill</span></div>', 1), fs=28),
    icard("🔎", "Find Skills", "כלי גילוי של Vercel לחיפוש בין סקילים קיימים. כלי גילוי, לא תו תקן: קוראים לפני שמתקינים.", 3,
          '<a href="https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md" target="_blank" rel="noopener noreferrer" dir="ltr" '
          'class="chip" style="align-self:flex-start;background:var(--c3);color:#fff;font-size:24px;text-decoration:none;">github.com/vercel-labs/skills ↗</a>'),
    icard("✨", "מתי לבנות לבד", "כשאין סקיל מתאים, והמשימה חוזרת על עצמה שוב ושוב.", 5)],
    'לפני שבונים סקיל, <span class="hi">בודקים אם מישהו כבר בנה</span>.'),
          "notes": "התקנה: מתחילים בעמוד Plugins (בסרגל הצד, או claude.ai/plugins). אם קיבלתם סקיל מאושר כקובץ ZIP: Add ואז Upload plugin. הסקיל מופיע תחת Your plugins. בגרסה קודמת של הממשק: Customize > Skills > + > Create skill > Upload a skill. אחרי ההתקנה מפעילים ובודקים בשיחה חדשה.\n\nדרישות: צריך ש-Code execution and file creation (בהגדרות החדשות: Create and edit files) יהיה פעיל. ב-Team/Enterprise מדיניות הארגון עשויה להגביל.\n\nFind Skills של Vercel הוא כלי גילוי, לא תו תקן: הוא לא אומר שמישהו בדק את הסקיל. קוראים את הסקיל לפני שמתקינים. לפני שבונים לבד, בודקים אם כבר יש."})
S.append({"type": "raw", "html": handson_slide(),
          "notes": "קודם מראים מצגת רגילה ב-Claude Slides: אפשר לערוך אותה ולייצא ל-PPTX או PDF. אחר כך שואלים: מה נרצה שיישמר בכל מצגת הנהלה? הערך של הסקיל: מיתוג, עברית, תבנית החלטות, מקורות ובדיקות, לא רק יצירת שקפים.\n\nכל אחד מעתיק את הפרומפט ובונים יחד את הסקיל. ב-HTML מבקשים נכסים מוטמעים, ובודקים בפועל תצוגה מקדימה לפני שמירה ל-PDF (Ctrl+P).\n\nבונוס אם נשאר זמן: Claude Design מתוך השיחה (האתר הנפרד נסגר ב-14 בדצמבר).\n\nדוגמה מוכנה לתוצר: המצגת הזו, ו-skills-example.html."})
_srcs = ''.join(f'<span class="chip" style="background:#fff;color:var(--c5);border:2px solid var(--c4);font-size:23px;padding:7px 16px;" dir="ltr">{n}</span>' for n in ["Google Drive", "Gmail", "Calendar", "Slack", "Notion"])
S.append({"type": "raw", "html": icards_slide("קונקטורים, אבטחה ופלאגינים", f'לחבר את Claude {acc("למקורות המידע שלכם")}', None, [
    icard("🔌", "Connectors", "גישה בהתאם לכלים שחיברנו. בודקים שם קובץ, בעלים ותאריך עדכון לפני שמסתמכים.", 1,
          f'<div class="fx wrap" style="gap:10px;">{_srcs}</div>' + foot("מדליקים רק מה שצריך למשימה", 1), fs=28),
    icard("🛡️", "אבטחת מידע", "בלי פרטים מזהים של חברי קהילה: מידע רפואי עולה רק אחרי התממה, ורק במסגרת מה שהארגון אישר. פעולות רגישות מאשרים ידנית.", 3, fs=28),
    icard("🦸", "פלאגינים · רשות", 'חבילת סקילים וחיבורים לתפקיד, בהתקנה אחת. פותחים את קטלוג <span dir="ltr">Plugins</span> ובוחרים, למשל פלאגין שיווק או כספים.', 5, fs=28, raw=True)],
    'אנחנו תמיד <span class="hi">הטייס שמאשר</span> לפני שליחה או שינוי של מידע ארגוני.'),
          "notes": "Connector מאפשר גישה בהתאם לכלים שחיברנו: Drive, Gmail, יומן, Slack, Notion. לא מבטיחים שיאתר את הגרסה העדכנית: בודקים שם קובץ, בעלים ותאריך עדכון לפני שמסתמכים. להבחין בין חיפוש וקריאה ב-Drive לבין יצירה ועריכה דרך Docs/Sheets/Slides, ובין קריאת דואר לשליחה. להראות איפה מחברים (עמוד Connectors או Plugins).\n\nלהדגיש את נהלי אבטחת המידע בעמותה שמטפלת בצעירים חולי סרטן: מידע רפואי או אישי לא עולה בלי התממה; הרשאות מינימליות, כלומר מחברים רק מה שצריך; פעולות רגישות מאשרים ידנית.\n\nאופציונלי, אם יש זמן ויש סקרנות: פלאגין הוא חבילה של סקילים (וגם הקונקטורים שהם צריכים) סביב תפקיד. Anthropic מפרסמת פלאגינים לתפקידים נפוצים, כמו כספים, משפטים, שיווק ותמיכה. פותחים את קטלוג Plugins ומראים פלאגין שיווק או כספים, שמתאים לקהל הזה. עמוד Plugins מאחד סקילים, קונקטורים ופלאגינים (בתוכניות האישיות מ-20 בנובמבר, ב-Team מ-30 בנובמבר, ב-Enterprise מ-7 בדצמבר). לבדוק מראש איזה נתיב מוצג בחשבון ההדגמה.\n\nכל קונקטור שמדליקים הוא כלי ש-Cowork יכול להגיע אליו, ולכן מדליקים רק את מה שצריך לכל משימה. חלק מהקונקטורים רק קוראים ומחפשים (כמו Drive), וחלקם גם יוצרים ועורכים: קוראים את התיאור לפני שמדליקים."})
S.append({"type": "raw", "html": icards_slide("סוכן בתוך הדפדפן", f'Claude בדפדפן: {acc("Claude בא אל האתר")}', None, [
    icard("🌐", "שתי דרכים", "הדפדפן המובנה ב-Claude Desktop, או התוסף Claude in Chrome. בהתאם לזמינות ולהרשאות.", 1, foot("בהדגמה: עמוד ציבורי בלבד", 1)),
    icard("🪄", "מה זה נותן", "הגשר לכלים בלי קונקטור: פורטלים ודשבורדים. הוא אוסף בדפדפן, ו-Cowork בונה את התוצר.", 3),
    icard("🛡️", "עבודה בטוחה", "בחלונית Chrome ברירת המחדל היא אישור אוטומטי. לפעולות רגישות בוחרים Manual.", 5, foot("אתם מתחברים לאתרים בעצמכם", 5))],
    'במקום להעתיק מאתרים ל-Claude, <span class="hi">מביאים את Claude לאתר</span>.'),
          "notes": "Claude יכול לעבוד מול אתר דרך הדפדפן המובנה ב-Desktop או דרך תוסף Chrome, בהתאם לזמינות ולהרשאות.\n\nהרשאות: בחלונית Cowork ב-Chrome, Automatically approve (Auto) היא ברירת המחדל המתועדת. Claude בודק כל פעולה ועוצר רק כשצריך. לפעולות רגישות עוברים ל-Manual. לא להבטיח ש״מאשרים כל פעולה חשובה״.\n\nהדגמה: עמוד ציבורי בלבד, עם בקשה למצוא מידע ולהחזיר קישור. בלי טופס ובלי התחברות."})
S.append({"type": "raw", "html": usecases_slide(),
          "notes": "בעשר דקות עדיף מקרה אחד משותף, וכל משתתף משלים את התבנית: מה התוצר? מה המקור המותר? מה חייב אימות? מי מאשר?\n\nדוגמת זכויות: משווים שני מקורות רשמיים, מסמנים שינוי, מצרפים קישור ותאריך ומעבירים לאישור מקצועי. לא מפקידים הכרעת זכאות בידי מודל."})
S.append({"type": "closing", "eyebrow": "צ'קליסט למחר בבוקר", "title": "5 צעדים קטנים, *לפי הסדר*",
          "points": [{"title": "הנחיות אישיות", "text": "שומרים את תוצאת הראיון ב-Instructions for Claude."},
                     {"title": "תיקייה מצומצמת", "text": "מכינים תיקייה לפרויקט ובודקים הרשאות."},
                     {"title": "משימה ובדיקה", "text": "מנסים משימה ובודקים את התוצר מול המקור."},
                     {"title": "Project", "text": "מרכזים את החומרים שאושרו, ומשתפים רק אם מתאים."},
                     {"title": "סקיל ראשון", "text": "הופכים תהליך שהצליח לסקיל ובודקים על מקרה חדש."}],
          "note": "Instructions · Projects · Skills · Plugins · בהצלחה!",
          "notes": "אל תנסו ליישם הכל ביום אחד, מתחילים מחמשת הצעדים לפי הסדר.\n\nלהזכיר שאפשר להדפיס את המצגת ל-PDF (Ctrl+P) כדי שהפרומפטים יישארו זמינים."})

json.dump({"meta": meta, "slides": S}, open('meeting-5.json', 'w'), ensure_ascii=False, indent=1)
print(len(S), 'slides')
