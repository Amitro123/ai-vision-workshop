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
        'onmouseup="this.blur()" onclick="cpx(this)">העתקה</button>')
CPJS = """<script>window.cpx=window.cpx||function(b){var box=b.closest('[data-cp]')||b.parentNode.parentNode;var f=box.querySelector('textarea.full');var t=f?f.value:box.querySelector('.prompt').innerText;
function ok(){b.textContent='הועתק ✓';setTimeout(function(){b.textContent='העתקה'},1600)}
function manual(){var ta=f;if(!ta){ta=document.createElement('textarea');ta.className='full';ta.value=t;box.appendChild(ta);}ta.hidden=false;ta.readOnly=true;ta.style.cssText='width:100%;height:150px;font-size:20px;direction:rtl;font-family:inherit;';ta.focus();ta.select();var d=false;try{d=document.execCommand('copy')}catch(e){}b.textContent=d?'הועתק ✓':'סמנו והעתיקו ידנית (Ctrl+C)';}
if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(ok,manual)}else{manual()}};</script>"""
PRINT_CSS = '<style>@media print{.copy-btn,.rv-btn,textarea.full{display:none!important}}</style>' + CPJS

def prompt_box(label, text, fs=30):
    return (f'<div class="glass fx col" data-cp="1" style="flex:1;padding:36px 52px;gap:30px;min-height:0;justify-content:center;">'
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
    return PRINT_CSS + head("דוגמאות · Instructions for Claude", f'כך נראות הנחיות {acc("שמתאימות לתפקיד")}',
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
    "d": ("1. התוצר", 1, ["טבלת השוואה", "תקציר מנהלים", "שקף החלטה", "שאלות לבירור"]),
    "i": ("2. המקורות", 3, ["שלושת מסמכי הליבה", "המשובים בלבד", "התקציב בלבד", "הפרוטוקול בלבד"]),
    "n": ("3. הדגש", 5, ["לקראת דיון בוועד המנהל", "עם המלצה מנומקת", "עם דגש על חריגות", "עם דגש על נתונים חסרים"]),
}

CW_TAIL = ' ציין מקור לכל נתון. אם אין מספיק מידע, הסבר מה חסר. טיוטה בלבד, ללא שינוי במקור או שליחה.'

def cowork_slide():
    rows = []
    for g, (lbl, c, opts) in CW.items():
        btns = ''.join(
            f'<button type="button" class="chip cw" data-g="{g}" data-c="{c}" data-v="{html.escape(o, quote=True)}" onmouseup="this.blur()" '
            f'style="font-family:inherit;cursor:pointer;font-size:22px;font-weight:700;border:2px solid var(--c{c});'
            f'background:{"var(--c%d)" % c if k == 0 else "#fff"};color:{"#fff" if k == 0 else "var(--ink)"};">{r(o)}</button>'
            for k, o in enumerate(opts))
        rows.append(f'<div class="fx ac" style="gap:24px;"><span class="fw8" style="font-size:28px;color:var(--c{c});width:190px;flex-shrink:0;">{lbl}</span>'
                    f'<div class="fx wrap" style="gap:12px;">{btns}</div></div>')
    first = {g: v[2][0] for g, v in CW.items()}
    prompt = f'הכן {first["d"]} על בסיס {first["i"]}, {first["n"]}.' + CW_TAIL
    out = (f'<div class="glass fx col" style="padding:28px 44px;gap:20px;">{"".join(rows)}</div>'
           f'<div class="inkcard fx col" style="margin-top:24px;padding:28px 44px;gap:14px;flex:1;justify-content:center;">'
           f'<div class="fx ac jb"><span class="chip" style="background:rgba(255,255,255,.14);color:var(--on-dark);">הפרומפט למשימה</span>{COPY}</div>'
           f'<p class="prompt cw-out fw6" style="font-size:27px;line-height:1.45;margin:0;color:var(--on-dark);">{r(prompt)}</p></div>')
    script = """<script>(function(){
var sel={d:0,i:0,n:0};var TAIL=" """ + CW_TAIL.strip() + """";
function upd(){var v={};document.querySelectorAll('.cw').forEach(function(b){var on=b.dataset.on==='1';
b.style.background=on?'var(--c'+b.dataset.c+')':'#fff';b.style.color=on?'#fff':'var(--ink)';if(on)v[b.dataset.g]=b.dataset.v;});
document.querySelector('.cw-out').textContent='הכן '+v.d+' על בסיס '+v.i+', '+v.n+'.'+TAIL;}
document.querySelectorAll('.cw').forEach(function(b,i){if(b.previousElementSibling===null)b.dataset.on='1';
b.addEventListener('click',function(){document.querySelectorAll('.cw[data-g="'+b.dataset.g+'"]').forEach(function(x){x.dataset.on='0'});b.dataset.on='1';upd();});});
upd();})();</script>"""
    return PRINT_CSS + head("בונה משימה", f'נוסחת המשימה: תוצר + מקורות + {acc("דגש")}',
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
    return head("מושגי יסוד", f'למה Claude לפעמים {acc("ממציא דברים")}?') + stage(row(llm, right, gap=28)) + \
        take('ניסוח משכנע <span class="hi">אינו הוכחה שהעובדה נכונה</span>. לא מסרנו תאריך? עדיף שישאל.')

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
    return head("מושגי יסוד · טוקנים", f'איך Claude קורא {acc("את מה שכתבנו")}?') + stage(row(main, side, gap=28)) + \
        take('המסקנה: מתחילים <span class="hi">מהמסמכים הרלוונטיים</span>, לא מכל הארכיון.')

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
           f'<div>{tag("✗ בקשה עמומה", False)}</div>{quote(r("״תמליץ על תוכנית להרחבה.״"), 30)}'
           f'<span class="muted fw6" style="font-size:24px;">על סמך מה? לאיזה קהל?</span></div>')
    good_q = ('״' + hi("אני בהנהלת חלאסרטן.") + ' ' + r("על בסיס שלושת קובצי התרגול, הכן טבלת השוואה לוועד לפי היקף, תקציב ומשוב.") + ' '
              + hi("ציין מקור לכל מספר, סמן מה חסר ואל תכריע במקום הוועד.") + '״')
    good = (f'<div class="glass fx col" style="flex:1.3;min-width:0;padding:24px 30px;gap:14px;justify-content:center;border-top:7px solid var(--c1);">'
            f'<div>{tag("✓ פרומפט מלא", True)}</div>{quote(good_q, 22)}'
            f'<span class="ink-t fw6" style="font-size:24px;">המודגש = מי שואל, ומה הגבולות</span></div>')
    ex = f'<div class="fx" style="gap:22px;flex:1;min-height:0;">{bad}{good}</div>'
    leftcol = f'<div class="fx col" style="flex:1.3;min-width:0;gap:22px;min-height:0;">{defs}{ex}</div>'
    return head("הנדסת פרומפטים", f'איך מגדירים {acc("משימה טובה")}?') + stage(row(comp, leftcol, gap=24)) + \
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
           f'{quote(r("״הפוך את דרך העבודה הזו לסקיל חוזר, בלי פרטים אישיים או נתונים חד־פעמיים.״"), 27)}</div>')
    right = f'<div class="fx col" style="flex:1.05;min-width:0;gap:22px;min-height:0;">{know}{ask}</div>'
    items = [("🥕", "המרכיבים", "הקלט והמקורות שהוא מקבל מכם."), ("📋", "שלבי ההכנה", "איך מעבדים, ובאיזה סדר."), ("👅", "מבחן טעם", "מה בודקים לפני שמגישים.")]
    its = ''.join(line(ic, t + ":", x, 5) for ic, t, x in items)
    chef = (f'<div class="glass fx col" style="flex:1;min-width:0;padding:30px 38px;gap:22px;justify-content:center;border-top:7px solid var(--c5);">'
            f'<div class="fx ac" style="gap:18px;"><span style="font-size:64px;line-height:1;">🧑‍🍳</span><div class="fx col"><span class="fw8" style="font-size:36px;color:var(--c5);">המתכון להכנת המנה המושלמת</span>'
            f'<span class="muted fw6" style="font-size:26px;">אתם כותבים, Claude מבשל</span></div></div>'
            f'{its}'
            f'<div style="background:var(--bg-2);border:2px solid var(--c4);border-radius:16px;padding:18px 24px;font-size:28px;line-height:1.4;" class="ink-t fw7">'
            f'🔥 אותו מתכון עוזר לשמור על <span style="color:var(--c1);">עקביות</span>. התוצאה עדיין דורשת בדיקה.</div></div>')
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
    right = f'<div class="fx col" style="flex:1;min-width:0;gap:18px;min-height:0;">{write}{does}</div>'
    lnk = '<a href="https://github.com/Amitro123/morning-briefing-dashboard" target="_blank" rel="noopener" class="glass fx ac" style="flex:none;gap:14px;padding:12px 26px;text-decoration:none;border:2px dashed var(--c1);"><span style="font-size:30px;">🔗</span><span class="fw7" style="font-size:23px;color:var(--c1);">הסקיל עצמו:</span><span dir="ltr" class="ink-t fw6" style="font-size:22px;unicode-bidi:isolate;">github.com/Amitro123/morning-briefing-dashboard</span></a>'
    return head("סקילים · דוגמה אמיתית", f'Skill שבניתי: {acc("תדריך בוקר")}') + stage(f'<div class="fx col" style="flex:1;gap:16px;min-height:0;">{row(right, left, gap=26)}{lnk}</div>') + \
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
               + mode("🔴", "מחיקה:", "לא כל מחיקה או פעולה תבקש אישור. לכן עובדים על עותק ומגבים.")
               + f'<div class="fx wrap" style="gap:10px;margin-top:auto;">{rules}</div></div>')
    return head("סדר ובטיחות", f'אתם מחליטים {acc("למה יש גישה")}') + stage(row(folder, control)) + \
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
                    r('בן 38, קריית אונו, נשוי ואב לשניים. עובד בקשת. בונה מערכות AI ביום-יום ומתרגם טכנולוגיה מורכבת לשפה פשוטה.'), 1)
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

exec(open('slides28.py', encoding='utf-8').read())

json.dump({"meta": meta, "slides": S}, open('meeting-5.json', 'w'), ensure_ascii=False, indent=1)
print(len(S), 'slides')
