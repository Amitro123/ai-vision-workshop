# ---------- 28-slide workshop (Dec 2026 revision) ----------
# Exec'd from gen.py after its helpers, so it shares their namespace.
from prompts import P, FIXES, PLAN_QS, DELEGATE, DELEGATE_OPTS, SKILL_TESTS

def pbox(pid, fs=26, summary=None, label=None, flex='1'):
    """Prompt box with a copy button. With summary, the slide shows the short version and copies the full text."""
    title, full = P[pid]
    lbl = label or title
    if summary:
        body = (f'<p class="ink-t fw6" style="font-size:{fs}px;line-height:1.45;margin:0;">{r(summary)}</p>'
                f'<span class="muted fw6" style="font-size:21px;">{r("כפתור ההעתקה מעתיק את הנוסח המלא (בדף העזר: " + pid + ")")}</span>'
                f'<textarea class="full" hidden readonly>{html.escape(full)}</textarea>')
    else:
        body = f'<p class="prompt ink-t fw5" style="white-space:pre-wrap;font-size:{fs}px;line-height:1.45;margin:0;">{r(full)}</p>'
    return (f'<div class="glass fx col" data-cp="1" style="flex:{flex};min-width:0;padding:24px 36px;gap:14px;min-height:0;justify-content:center;">'
            f'<div class="fx ac jb" style="gap:12px;"><span class="chip" style="background:var(--bg-2);color:var(--c5);font-size:22px;">{r(lbl)}</span>{COPY}</div>{body}</div>')

def card(title, inner, c, flex=1, pad='26px 34px', gap=14, center=True):
    return (f'<div class="glass fx col" style="flex:{flex};min-width:0;min-height:0;padding:{pad};gap:{gap}px;{"justify-content:center;" if center else ""}border-top:7px solid var(--c{c});">'
            + (f'<span class="fw8" style="font-size:32px;color:var(--c{c});">{title}</span>' if title else '') + inner + '</div>')

def line(text, c=1, fs=27, raw=False):
    return (f'<div class="fx" style="gap:14px;align-items:baseline;"><span class="bullet" style="background:var(--c{c});width:14px;height:14px;flex-shrink:0;"></span>'
            f'<span class="ink-t fw6" style="font-size:{fs}px;line-height:1.4;">{text if raw else r(text)}</span></div>')

def numbered(items, fs=27, sub_fs=23):
    out = ''
    for i, (t, x) in enumerate(items, 1):
        c = [1, 3, 5, 2, 6, 1, 3][i - 1]
        out += (f'<div class="fx" style="gap:16px;align-items:flex-start;"><span class="numchip" style="background:var(--c{c});width:44px;height:44px;font-size:22px;flex-shrink:0;">{i}</span>'
                f'<div class="fx col" style="gap:2px;"><span class="ink-t fw8" style="font-size:{fs}px;">{r(t)}</span>'
                + (f'<span class="muted fw5" style="font-size:{sub_fs}px;line-height:1.35;">{r(x)}</span>' if x else '') + '</div></div>')
    return out

def col(*parts, flex=1, gap=18):
    return f'<div class="fx col" style="flex:{flex};min-width:0;min-height:0;gap:{gap}px;">{"".join(parts)}</div>'

MOCK = '<span class="chip" style="background:var(--c6);color:#fff;font-size:21px;">נתוני תרגול מדומים</span>'

# 3 · opening demo
def demo_slide():
    docs = ''.join(f'<div class="fx ac" style="gap:16px;padding:14px 20px;border-radius:14px;background:#fff;border:2px solid var(--c4);">'
                   f'<span style="font-size:40px;">{ic}</span><div class="fx col"><span class="ink-t fw8" style="font-size:27px;">{r(t)}</span>'
                   f'<span class="muted fw5" style="font-size:21px;" dir="ltr">{f}</span></div></div>'
                   for ic, t, f in [("📝", "פרוטוקול ישיבת הנהלה", "01-board-minutes.md"), ("💰", "תקציב מול ביצוע", "02-budget.csv"), ("💬", "משוב משתתפים", "03-feedback.csv")])
    left = card('📂 שלושה מסמכים', f'<div>{MOCK}</div>{docs}', 5, flex=.8)
    q = quote(r("״יש זמן ותקציב לבחון הרחבה של תוכנית אחת בלבד. איזו תוכנית כדאי להביא לוועד המנהל, ומה עדיין איננו יודעים?״"), 27)
    right = col(card('🎯 שאלת ההנהלה', q, 1, flex='none'), pbox("P01", 25, summary="שלוש תובנות, שתי תוכניות להשוואה, פערים בין תקציב למשוב, שאלות להכרעה וטיוטת שקף. מקור לכל נתון, בלי להשלים מידע ובלי לשנות קבצים.", label="P01 · הדגמת פתיחה"), flex=1.2)
    return PRINT_CSS + head("הדגמה של המנחה · אתם רק צופים", f'מה אפשר לעשות {acc("בשלוש דקות")}?',
                            r("אפשר לבחון הרחבה של תוכנית אחת. מה הייתם רוצים לדעת לפני שבוחרים?")) + stage(row(right, left, gap=26)) + \
        take('ההנהלה מחליטה. <span class="hi">Claude מכין חומר להחלטה</span>.')

# 4 · agenda
def agenda28_slide():
    items = [("✍️", "משפרים תשובה", "ומגדירים העדפות אישיות", 1, "שקפים 5–11"),
             ("🔍", "מנתחים ובודקים", "שלושה מסמכים, ומאתרים טעות", 3, "שקפים 12–17"),
             ("📊", "חוקרים ומציגים", "מקורות, מחקר ודשבורד", 5, "שקפים 18–21"),
             ("🔁", "הופכים הצלחה לתהליך", "סקיל, בדיקה ותכנון אישי", 2, "שקפים 22–28")]
    cards = []
    for i, (ic, t, x, c, ex) in enumerate(items, 1):
        cards.append(f'<div class="glass fx col" style="flex:1;min-width:0;padding:30px 30px;gap:14px;border-top:7px solid var(--c{c});">'
                     f'<div class="fx ac jb"><span style="font-size:64px;line-height:1;">{ic}</span><span class="numchip" style="background:var(--c{c});">{i}</span></div>'
                     f'<span class="fw8" style="font-size:36px;color:var(--ink);margin-top:12px;">{r(t)}</span>'
                     f'<p class="muted fw5" style="font-size:28px;line-height:1.4;margin:0;">{r(x)}</p>'
                     f'<span class="chip" style="margin-top:auto;background:var(--bg-2);color:var(--c5);font-size:21px;">{r(ex)}</span></div>')
    task = ('<div class="glass fx ac" style="flex:none;gap:18px;padding:16px 30px;border:2px dashed var(--c3);">'
            '<span style="font-size:40px;">📌</span><span class="ink-t fw7" style="font-size:27px;">'
            + r("עכשיו: רשמו משימה אחת שחוזרת אצלכם כל שבוע. נחזור אליה בסוף.") + '</span>'
            '<a href="workshop-kit/workshop-kit-participants.zip" download class="chip" style="margin-inline-start:auto;background:var(--c1);color:#fff;font-size:22px;text-decoration:none;">⬇️ ערכת התרגול</a></div>')
    return head("מה הולך לקרות היום", f'שעתיים, ארבע תחנות, {acc("תוצר אחד בידיים")}') + \
        stage(f'<div class="fx col" style="flex:1;gap:20px;min-height:0;">{row(*cards, gap=22)}{task}</div>') + \
        take('נצא עם <span class="hi">הנחיות אישיות, תוצר שבדקנו ומשימה לשבוע הקרוב</span>.')

# 7 · context, quota, memory
def context28_slide():
    import base64
    img = base64.b64encode(open('assets/context-meter.png', 'rb').read()).decode()
    three = row(icard("🧠", "הקשר", "מה נמצא מול Claude עכשיו, בשיחה הזו.", 1, fs=27),
                icard("⛽", "מכסה", "כמה שימוש נשאר לכם בחשבון. מתחדשת לפי התוכנית.", 3, fs=27),
                icard("🗂️", "זיכרון", "מה עשוי להגיע משיחות קודמות. לא כל פרט נשמר.", 5, fs=27), gap=22)
    bottom = (f'<div class="glass fx ac" style="flex:none;height:190px;gap:40px;padding:20px 44px;border-top:7px solid var(--c3);">'
              f'<div class="fx col" style="flex:1;gap:8px;"><span class="fw8" style="font-size:32px;color:var(--c3);">📊 בצילום: מד ההקשר</span>'
              f'<span class="ink-t fw6" style="font-size:27px;line-height:1.4;">{r("335.2K מתוך 1M, כ-34%. שאלה לקהל: נשארו לי 66% מהמנוי? לא.")}</span></div>'
              f'<img src="data:image/png;base64,{img}" alt="מד ההקשר ב-Claude: 34% בשימוש, 335.2k מתוך 1M" '
              f'style="height:100%;max-height:150px;width:auto;border-radius:12px;border:1px solid var(--c4);background:#fff;padding:10px 16px;box-sizing:content-box;"></div>')
    return head("חלון ההקשר", f'כמה מידע נמצא {acc("מול Claude")} עכשיו?') + \
        stage(f'<div class="fx col" style="flex:1;gap:22px;min-height:0;">{three}{bottom}</div>') + \
        take('נושא חדש ולא קשור? <span class="hi">לפעמים עדיף לפתוח שיחה חדשה</span>.')

# 9 · feedback rounds
def feedback_slide():
    rows = ''
    for i, (lbl, txt) in enumerate(FIXES):
        c = [1, 3, 5, 2, 6, 1][i]
        rows += (f'<div class="glass fx ac" data-cp="1" style="gap:18px;padding:12px 22px;border-inline-start:7px solid var(--c{c});">'
                 f'<span class="fw8" style="font-size:25px;color:var(--c{c});width:220px;flex-shrink:0;">{r(lbl)}</span>'
                 f'<span class="prompt ink-t fw5" style="font-size:24px;line-height:1.35;flex:1;">{r(txt)}</span>{COPY}</div>')
    fd = '<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate;">04-My-Work/first-draft.md</span>'
    side = card('🔁 התרגול הראשון שלכם', numbered([("פותחים שיחה חדשה", None), ("מצרפים טיוטה מהערכה", None), ("בוחרים שורה ושולחים", "מה לא טוב בטיוטה?"), ("שולחים עוד שורה", "ומשווים לפני ואחרי")], 26, 22)
                + f'<span class="muted fw6" style="font-size:22px;">📄 {r("הטיוטה בערכה:")}<br>{fd}</span>', 5, flex=.55)
    return PRINT_CSS + head("תרגול · שיפור בסבבים", f'התשובה הראשונה היא {acc("טיוטה")}') + \
        stage(row(f'<div class="fx col" style="flex:1.45;min-width:0;gap:12px;justify-content:center;">{rows}</div>', side, gap=24)) + \
        take('לא צריך לכתוב פרומפט מושלם. <span class="hi">צריך לדעת לתת פידבק טוב</span>.')

# 10 · reverse interview, short + full
def interview28_slide():
    st = numbered([("מעתיקים ומדביקים", "הגרסה הקצרה: 3 שאלות"), ("עונים ועורכים", "מסירים מידע אישי מהסיכום"),
                   ("שומרים", "ב-Instructions for Claude, אם זמין. אחרת בדף האישי בערכה")], 28, 23)
    full = (f'<div class="glass fx ac jb" data-cp="1" style="flex:none;gap:16px;padding:14px 30px;">'
            f'<span class="ink-t fw7" style="font-size:24px;">{r("רוצים להעמיק בבית? הראיון המלא: 10 שאלות בשני סבבים (P02B)")}</span>{COPY}'
            f'<textarea class="full" hidden readonly>{html.escape(P["P02B"][1])}</textarea></div>')
    left = card(None, st, 3, flex=.75, gap=30)
    right = col(pbox("P02", 26, label="P02 · הראיון ההפוך הקצר"), full, flex=1.25)
    return PRINT_CSS + head("תרגול: הראיון ההפוך", f'מה חשוב ש-Claude {acc("ידע עליי")}?', r("נותנים ל-Claude לראיין אתכם, ומקבלים טיוטת הנחיות אישיות.")) + \
        stage(row(left, right)) + take('מכאן <span class="hi">לא צריך לכתוב מחדש</span> את אותן העדפות.')

# 13 · delegation quiz
def delegate_slide():
    opts = ''.join(f'<button type="button" class="chip dg-opt" data-k="{k}" onmouseup="this.blur()" style="font-family:inherit;cursor:pointer;font-size:26px;font-weight:700;'
                   f'padding:16px 26px;border:3px solid var(--c{[1,3,5][k]});background:#fff;color:var(--ink);">{r(o)}</button>' for k, o in enumerate(DELEGATE_OPTS))
    qs = '<div class="dg-print" style="display:none;">' + ''.join(f'<div class="ink-t fw6" style="font-size:24px;">{i}. {r(c)}</div>' for i, (c, _, _) in enumerate(DELEGATE, 1)) + '</div>'
    quiz = (f'<div class="glass fx col dg-live" style="flex:1.4;min-width:0;padding:30px 40px;gap:22px;justify-content:center;border-top:7px solid var(--c1);">'
            f'<div class="fx ac jb"><span class="muted fw7" style="font-size:24px;">מקרה <span class="dg-n">1</span>/6</span>'
            f'<span class="muted fw6" style="font-size:21px;">{r("הצעה לתרגול, לא מדיניות רשמית")}</span></div>'
            f'<span class="dg-case ink-t fw8" style="font-size:38px;line-height:1.3;"></span>'
            f'<div class="fx wrap" style="gap:14px;">{opts}</div>'
            f'<div class="dg-why" style="min-height:84px;font-size:26px;line-height:1.4;" aria-live="polite"></div>'
            f'<div class="fx" style="gap:14px;"><button type="button" class="chip dg-next" onmouseup="this.blur()" style="font-family:inherit;cursor:pointer;font-size:24px;background:var(--c1);color:#fff;border:0;">הבא ←</button>'
            f'<button type="button" class="chip dg-reset" onmouseup="this.blur()" style="font-family:inherit;cursor:pointer;font-size:24px;background:#fff;color:var(--c5);border:2px solid var(--c4);">איפוס</button></div>{qs}</div>')
    four = card('🧭 ארבע שאלות לפני שמוסרים', numbered([("מה נכון להאציל?", None), ("מה בדיוק לבקש?", None), ("איך נבדוק?", None), ("מי מאשר?", None)], 30), 5, flex=.75, gap=24)
    data = json.dumps([[c, k, w] for c, k, w in DELEGATE], ensure_ascii=False).replace('<', '\\u003c')
    script = """<script>(function(){var D=%s,O=%s,i=0;var root=document.currentScript.parentNode;
function q(s){return root.querySelector(s)}
function show(){q('.dg-n').textContent=i+1;q('.dg-case').textContent=D[i][0];q('.dg-why').innerHTML='';
root.querySelectorAll('.dg-opt').forEach(function(b){b.style.background='#fff';b.style.color='var(--ink)';b.textContent=O[+b.dataset.k];});}
root.querySelectorAll('.dg-opt').forEach(function(b){b.addEventListener('click',function(){var k=+b.dataset.k,rec=D[i][1];
root.querySelectorAll('.dg-opt').forEach(function(x){var kk=+x.dataset.k;x.textContent=O[kk]+(kk===rec?' ✓ ההמלצה':'')+(kk===k&&kk!==rec?' · הבחירה שלכם':'');
if(kk===rec){x.style.background='var(--c1)';x.style.color='#fff';}else{x.style.background='#fff';x.style.color='var(--ink)';}});
q('.dg-why').innerHTML='<b>'+(k===rec?'מסכימים. ':'שווה לדון. ')+'</b>'+D[i][2];});});
q('.dg-next').addEventListener('click',function(){i=(i+1)%%D.length;show();});
q('.dg-reset').addEventListener('click',function(){i=0;show();});show();})();</script>""" % (data, json.dumps(DELEGATE_OPTS, ensure_ascii=False))
    pcss = '<style>@media print{.dg-opt,.dg-next,.dg-reset,.dg-why,.dg-case{display:none!important}.dg-print{display:flex!important;flex-direction:column;gap:8px}}</style>'
    return pcss + head("תרגול · חלוקת אחריות", f'מה מאצילים, ומה {acc("משאירים לאדם")}?') + \
        stage(row(f'<div class="fx col" style="flex:1.4;min-width:0;">{quiz}{script}</div>', four, gap=24)) + \
        take('לא מקלידים סיפורי מקרה אמיתיים. <span class="hi">מאצילים עבודה, לא שיקול דעת</span>.')

# 16 · the practice: P03 + P04
def practice28_slide():
    left = card('📎 מצרפים את שלושת הקבצים', numbered([("הודעה 1: גישה ותוכנית", "Claude מפרט מה קרא, מציע תוכנית ועוצר"), ("מאשרים או מתקנים", "עוצרים אותו במפורש, לא מניחים שיעצור לבד"),
                                                    ("הודעה 2: ניתוח והשוואה", "טבלה, מקור לכל נתון, נוסחה לכל חישוב")], 27, 23), 3, flex=.72, gap=24)
    right = col(pbox("P03", 24, label="P03 · הודעה 1"),
                pbox("P04", 25, summary="טבלת השוואה: משתתפים, תקציב מול ביצוע, עלות למשתתף, שביעות רצון ומספר משיבים. מקור לכל נתון, שתי הגרסאות כשיש סתירה, ״לא צוין״ כשחסר. בסוף: המלצה מותנית, טיעון נגד ושתי שאלות להנהלה.", label="P04 · הודעה 2"), flex=1.28)
    return PRINT_CSS + head("תרגול · שלושה מסמכים", f'איזו תוכנית {acc("נביא לדיון")}?') + stage(row(left, right, gap=24)) + \
        take('אפשר לעצור באמצע ולכוון: <span class="hi">״אל תדרג רק לפי מספר משתתפים״</span>.')

# 17 · verification with reveal
def verify_slide():
    tri = ''.join(f'<span class="chip" style="background:var(--c{c});color:#fff;font-size:25px;padding:10px 20px;">{r(t)}</span>'
                  for t, c in [("כתוב במקור", 1), ("חישוב שלנו", 3), ("פרשנות שדורשת החלטה", 5)])
    steps = numbered([("פותחים את המקור של מספר אחד", "את השורה בקובץ, בעצמכם"), ("מחשבים אותו בעצמכם", None),
                      ("מוצאים סתירה אחת ופרט חסר אחד", None), ("מה השתנה בהמלצה?", None)], 27, 22)
    left = card('🔎 בודקים בעצמנו', f'<div class="fx wrap" style="gap:10px;">{tri}</div>{steps}', 1, flex=1, gap=18)
    key = ('<div class="rv-h fx col" style="visibility:hidden;gap:8px;font-size:23px;line-height:1.4;" class="ink-t">'
           + ''.join(f'<span class="ink-t fw6">• {r(t)}</span>' for t in [
               "מנטורינג: 60 משתתפים בתקציב מול 72 בפרוטוקול. לא בוחרים מספר ודאי.",
               "עלות למשתתף במנטורינג: 760 לפי 60, או כ-633 לפי 72.",
               "חזרה לתעסוקה: 3,000 ש״ח מעל התקציב, 700 ש״ח למשתתף.",
               "ציון 4.8 במנטורינג נשען על 12 משיבים בלבד.",
               "בפרוטוקול אין אחראי לבדיקת הקיבולת."]) + '</div>')
    reveal = ('<div class="glass fx col" style="flex:1;min-width:0;padding:22px 34px;gap:12px;border-top:7px solid var(--c5);">'
              '<div class="fx ac jb"><span class="fw8" style="font-size:30px;color:var(--c5);">🗝️ מה היה שם?</span>'
              '<button type="button" class="chip rv-btn" onmouseup="this.blur()" onclick="var k=this.closest(\'.glass\').querySelector(\'.rv-h\');k.style.visibility=\'visible\';this.textContent=\'נחשף\'" '
              'style="font-family:inherit;cursor:pointer;font-size:22px;background:var(--c5);color:#fff;border:0;">חשיפת בדיקה</button></div>' + key + '</div>')
    right = col(reveal, pbox("P05", 22, summary="שלוש טענות מרכזיות: מקור מדויק, הפרדה בין עובדה, חישוב ופרשנות, וחישובים שאפשר לשחזר.", label="P05 · בודקים תשובה", flex='none'), flex=1.05, gap=16)
    return PRINT_CSS + head("בדיקת תוצר", f'איך יודעים שהתוצאה {acc("נכונה")}?', r("תוצר יפה הוא לא בהכרח תוצר אמין.")) + stage(row(left, right, gap=24)) + \
        take('לא מסתפקים בבקשה מ-Claude לבדוק את עצמו. <span class="hi">פותחים את המקור בעצמנו</span>.')

# 18 · instructions, memory, project, approved docs
def project28_slide():
    cards = row(icard("🪪", "Instructions", "איך לעבוד איתי", 1, fs=26), icard("🗂️", "Memory", "מה עשוי להיזכר משיחות", 3, fs=26),
                icard("📁", "Project", "סביבת העבודה של התכנון השנתי", 5, fs=26), icard("✅", "מסמכי הפרויקט", "מה אישרנו כמקור", 2, fs=26), gap=18)
    demo = (f'<div class="fx" style="flex:none;gap:22px;">'
            f'<div class="glass fx col" style="flex:.8;min-width:0;padding:18px 30px;gap:8px;justify-content:center;border-top:7px solid var(--c5);">'
            f'<span class="fw8" style="font-size:27px;color:var(--c5);">{r("הדגמה: ״תכנון שנתי | תרגול״")}</span>'
            f'<span class="ink-t fw5" style="font-size:23px;line-height:1.4;">{r("יוצרים פרויקט ומעלים 6 קבצים: שלושת קובצי 01-Core ושלושה מ-02-Context (ארגון וערכים, דוגמאות סגנון, סיכומי תוכניות). מדביקים את P06 בהוראות.")}</span></div>'
            + pbox("P06", 23, summary="פותחים בהחלטה הנדרשת, מקור לכל מספר, הפרדה בין עובדות, חישובים והמלצות. רק החלטה שנרשמה במסמך המוסכם היא סופית.", label="P06 · הוראות לפרויקט", flex='1.2') + '</div>')
    return PRINT_CSS + head("הקשר משותף", f'מה Claude יודע עליי, ומה {acc("הצוות יודע יחד")}?') + \
        stage(f'<div class="fx col" style="flex:1;gap:20px;min-height:0;">{cards}{demo}</div>') + \
        take('החלטה חשובה של ההנהלה שומרים <span class="hi">במסמך מוסכם</span>, לא רק בזיכרון של Claude.')

# 19 · source map
def sources_slide():
    hdr = ["מה צריך", "איפה נמצא", "מי מאשר"]
    data = [("💰 תקציב", "גיליון מאושר", "אחראי כספים"), ("📋 תוכניות", "סיכומי פעילות", "אחראי תוכנית"),
            ("🏛️ החלטות", "פרוטוקול מאושר", "הנהלה"), ("🗣️ שפה", "דוגמאות שפורסמו ואושרו", "צוות קהילה"), ("✏️ השורה שלכם", "?", "?")]
    th = ''.join(f'<th style="padding:12px 18px;font-size:24px;color:var(--c5);text-align:start;">{r(h)}</th>' for h in hdr)
    trs = ''.join('<tr>' + ''.join(f'<td style="padding:12px 18px;font-size:26px;border-top:1px solid var(--c4);" class="ink-t fw6">{r(v)}</td>' for v in rw) + '</tr>' for rw in data)
    table = card('🗺️ מפת מקורות', f'<table style="border-collapse:collapse;width:100%;"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>'
                 f'<span class="muted fw6" style="font-size:22px;">{r("ממלאים שורה אחת: מה צריך, איפה, מי מאשר, מה מותר לקרוא ומה מותר לשנות.")}</span>', 1, flex=1.3, gap=12)
    three = card('🔌 שלוש דרכים להביא מידע', line("קובץ שצירפתם לשיחה", 1, 26) + line("חיבור לכלי (Connector), לפי ההרשאה שנתתם", 3, 26)
                 + line("חיפוש באינטרנט", 5, 26)
                 + f'<div style="margin-top:8px;padding-top:14px;border-top:2px dashed var(--c4);" class="ink-t fw6"><span style="font-size:23px;line-height:1.4;">{r("Plugin יכול לארוז כלים וסקילים לתפקיד אחד.")}</span></div>', 5, flex=.8, gap=16)
    return head("מקורות והרשאות", f'איפה נמצא {acc("המידע שאנחנו צריכים")}?') + stage(row(table, three, gap=24)) + \
        take('לפני שסומכים על מסמך: <span class="hi">בודקים תאריך ובעלים</span>. לא מחברים חשבונות אמיתיים רק כדי להדגים.')

# 20 · research
def research_slide():
    check = numbered([("מדביקים את P07", "Claude מחפש ברשת קרנות ומחזיר רשימה"), ("פותחים קישור רשמי אחד מהרשימה", None), ("בודקים: הזכאות והתאריך באמת כתובים שם?", None)], 26)
    fb = f'<span class="muted fw6" style="font-size:22px;">{r("אין חיפוש ברשת? מצרפים את שני הקבצים מהתיקייה")} <span dir="ltr" style="unicode-bidi:isolate;white-space:nowrap;">03-Research-Fallback</span></span>'
    left = card('🔬 מה עושים', check + fb, 3, flex=.85, gap=14)
    right = pbox("P07", 25, summary="עד חמש קרנות למימון חזרה לתעסוקה. לכל אחת: מטרה, זכאות, סכום ומועד, קישור רשמי ותאריך בדיקה. מה שלא אומת מסומן בנפרד. לא ממלאים את הרשימה בכוח, ולא פונים לקרנות.", label="P07 · מחקר מענקים", flex='1.15')
    return PRINT_CSS + head("Claude כחוקר", f'איזו קרן {acc("שווה לבדוק")}?', r("מקרה מבחן, לא החלטה שכבר התקבלה.")) + stage(row(right, left, gap=24)) + \
        take('אפס תוצאות תקפות <span class="hi">זו תשובה לגיטימית</span>.')

# 21 · from answer to output
def output_slide():
    kinds = ''.join(f'<span class="chip" style="background:{"var(--c1)" if k == "דשבורד" else "#fff"};color:{"#fff" if k == "דשבורד" else "var(--c5)"};border:2px solid var(--c4);font-size:25px;padding:10px 20px;">{r(k)}</span>'
                    for k in ["מסמך", "מצגת", "טבלה", "דשבורד", "שאלון", "עמוד מידע"])
    checks = line("לא הומצאו גרפים או נתונים", 1, 26) + line("הסתירה עדיין נראית", 3, 26) + line("המספרים זהים לטבלה שבדקנו", 5, 26) + line("ערך חסר לא מוצג כאפס", 2, 26)
    left = col(card('🧰 מה אפשר לקבל', f'<div class="fx wrap" style="gap:10px;">{kinds}</div>', 5, flex='none'), card('✅ בודקים לפני שמציגים', checks, 1, flex=1, gap=12), flex=.85)
    right = pbox("P08", 25, summary="דשבורד בעברית לאותן שלוש תוכניות: משתתפים, תקציב מול ביצוע, שביעות רצון ומשיבים. מקורות, סתירות וחוסרים באזור בולט, כותרת ״נתוני תרגול מדומים״ ושאלה אחת להחלטה.", label="P08 · דשבורד להנהלה", flex='1.15')
    return PRINT_CSS + head("מתשובה לתוצר", f'תוצר שאפשר {acc("לעבוד איתו")}') + stage(row(right, left, gap=24)) + \
        take('מצגת רגילה אפשר ליצור גם בלי סקיל. <span class="hi">אז מה כדאי שלא נצטרך להסביר מחדש?</span>')

# 24 · find, check, try
def find_slide():
    cards = row(icard("🔎", "1. בודקים אם קיים", "אולי מישהו כבר כתב סקיל כזה, בארגון או בקטלוג.", 1, fs=29),
        icard("🧐", "2. בודקים מי כתב ומה הוא עושה", "קוראים את ההוראות. התקנה היא לא הבטחת איכות.", 3, fs=29),
        icard("🧪", "3. מפעילים על קלט מדומה", "רק אחרי שעבד על דוגמה, מנסים על חומר אמיתי.", 5, fs=29))
    lnk = '<a href="https://github.com/vercel-labs/skills/blob/main/skills%2Ffind-skills%2FSKILL.md" target="_blank" rel="noopener" class="glass fx ac" style="flex:none;gap:14px;padding:12px 26px;text-decoration:none;border:2px dashed var(--c1);"><span style="font-size:30px;">🔗</span><span class="fw7" style="font-size:23px;color:var(--c1);">כלי גילוי לדוגמה, find-skills של Vercel:</span><span dir="ltr" class="ink-t fw6" style="font-size:22px;unicode-bidi:isolate;">github.com/vercel-labs/skills/blob/main/skills%2Ffind-skills%2FSKILL.md</span></a>'
    return head("לא להמציא את הגלגל", f'מוצאים, מתאימים {acc("או יוצרים")}?') + \
        stage(f'<div class="fx col" style="flex:1;gap:20px;min-height:0;">{cards}{lnk}</div>') + \
        take('כלי גילוי עוזר למצוא, <span class="hi">אבל הוא לא הוכחת בטיחות</span>.')

# 25 · branded presentation skill
def handson28_slide():
    one = card('📄 מצגת חד־פעמית', line("מבקשים, מקבלים, מתקנים", 6, 26) + line("בפעם הבאה מסבירים הכול מחדש", 6, 26), 6, flex='none', gap=10)
    rec = card('🔁 תהליך חוזר עם סקיל', line("שפה ותבנית החלטה קבועות", 1, 26) + line("מיתוג, מקורות ובדיקות", 1, 26) + line("שקף פתיחה: שאלת ההחלטה. שקף סיום: הצעד הבא", 1, 26), 1, flex=1, gap=10)
    left = col(one, rec, flex=.85)
    right = pbox("P09", 24, summary="סקיל halasartan-presentation: שואל על קהל, החלטה ונכסים מאושרים לפני שמתחיל. מפריד עובדות, חישובים, המלצות וחוסרים. HTML עצמאי בעברית עם בדיקות כיווניות והדפסה. לא ממציא נתונים או לוגו, לא מפרסם.", label="P09 · סקיל מצגות הנהלה", flex='1.15')
    return PRINT_CSS + head("הדגמה משותפת · לא מתקינים כלום", f'אם Claude כבר יודע להכין מצגת, {acc("למה צריך סקיל")}?') + stage(row(right, left, gap=24)) + \
        take('כל אחד מציע <span class="hi">כלל אחד</span> שייכנס למתכון.')

# 26 · test, then schedule
def test_schedule_slide():
    rows = ''.join(f'<tr><td style="padding:9px 16px;font-size:24px;border-top:1px solid var(--c4);" class="ink-t fw7">{r(a)}</td>'
                   f'<td style="padding:9px 16px;font-size:24px;border-top:1px solid var(--c4);" class="ink-t fw5">{r(b)}</td></tr>' for a, b in SKILL_TESTS)
    table = card('🧪 קודם בודקים', f'<table style="border-collapse:collapse;width:100%;"><thead><tr><th style="padding:8px 16px;font-size:22px;color:var(--c1);text-align:start;">קלט לבדיקה</th>'
                 f'<th style="padding:8px 16px;font-size:22px;color:var(--c1);text-align:start;">הסימן להצלחה</th></tr></thead><tbody>{rows}</tbody></table>'
                 f'<span class="muted fw6" style="font-size:21px;">{r("בסדנה מתרגלים שניים: נתון חסר וקהל יעד שהשתנה.")}</span>', 1, flex=1.1, gap=8)
    right = col(card('🕘 רק אחר כך מתזמנים', line("מתזמנים טיוטה, לא שליחה", 3, 25) + line("בודקים שעה, אזור זמן ומועד הריצה הבאה", 3, 25), 3, flex='none', gap=8),
                pbox("P10", 22, summary="הצעה לתזמון טיוטת סיכום שבועי בכל חמישי ב-15:00 שעון ישראל, ממקורות שבחרתם. בלי שליחה, ובלי הפעלה לפני אישור מפורש.", label="P10 · דוגמה לתזמון"), flex=.9, gap=16)
    return PRINT_CSS + head("בדיקה ותזמון", f'איך יודעים שהסקיל עובד, ו{acc("מתי מתזמנים")}?') + stage(row(table, right, gap=24)) + \
        take('בסדנה <span class="hi">לא מפעילים</span> משימה מתוזמנת אמיתית.')

# 27 · personal plan
def plan_slide():
    qs = ''.join(f'<div class="fx ac" style="gap:16px;"><span class="numchip" style="background:var(--c{[1,2,3,5,6,1,2][i]});width:42px;height:42px;font-size:22px;flex-shrink:0;">{i + 1}</span>'
                 f'<span class="fw6" style="font-size:26px;color:var(--on-dark);line-height:1.3;">{r(q)}</span></div>' for i, q in enumerate(PLAN_QS))
    tmpl = "\n".join(f"{i}. {q}" for i, q in enumerate(PLAN_QS, 1))
    right = (f'<div class="inkcard fx col" data-cp="1" style="flex:1.35;min-width:0;padding:26px 40px;gap:14px;justify-content:center;">'
             f'<div class="fx ac jb"><span class="fw8" style="font-size:30px;color:var(--highlight);">🧭 המשימה שרשמתם בהתחלה</span>{COPY}</div>{qs}'
             f'<textarea class="full" hidden readonly>{html.escape(tmpl)}</textarea></div>')
    timing = numbered([("3 דקות לבד", "ממלאים את שבע השאלות"), ("4 דקות בזוגות", "אחד מסביר, השני מאתגר את הבדיקה"), ("4 דקות יחד", "מפצחים מקרה אחד על המסך")], 26, 22)
    ex = ''.join(f'<span class="chip" style="background:var(--bg-2);color:var(--c5);font-size:21px;">{r(t)}</span>' for t in ["תקציר לקרן", "השוואת עדכוני זכויות", "מעקב החלטות ישיבה"])
    left = card('⏱️ 11 דקות', timing + f'<span class="muted fw6" style="font-size:22px;">נתקעתם? דוגמאות:</span><div class="fx wrap" style="gap:8px;">{ex}</div>', 3, flex=.85, gap=16)
    return PRINT_CSS + head("עכשיו תורכם", f'מה תעשו {acc("אחרת השבוע")}?') + stage(row(right, left, gap=24)) + \
        take('לא אוספים תשובות. <span class="hi">כל אחד שומר אצלו</span>.')


def N(time, show, ask, ok, nxt, fallback=None):
    t = f"⏱️ {time} דקות.\n\nמה מראים: {show}\n\nמה מבקשים: {ask}\n\nמתי ממשיכים: {ok}\n\nמעבר: {nxt}"
    return t + (f"\n\nאם משהו לא עובד: {fallback}" if fallback else "")

S = []
S.append({"type": "cover", "mode": "dark", "eyebrow": "סדנת המשך · הנהלת חלאסרטן",
          "title": "להפוך את Claude\n*לשותף עבודה* שמכיר אתכם",
          "subtitle": "ממשימה אחת שחוזרת כל שבוע, לתהליך שאפשר לבדוק ולהפעיל שוב.",
          "notes": N(1, "שער.", "ברוכים הבאים לסדנת ההמשך. במפגש הקודם טעמנו מהעולם של AI, היום עובדים איתו על משימה אמיתית.", "כולם מחוברים ויש להם את קישור הערכה.",
                     "קצת עליי.") + "\n\nלא מבטיחים חיסכון של X שעות ולא זיכרון מושלם. מבטיחים דרך עבודה שאפשר לבדוק."})
S.append({"type": "raw", "html": about_slide(),
          "notes": N(3, "שני הכרטיסים: מי אני, והמסע שלי.", "שום דבר, רק להקשיב.", "סיימתי את הסיפור.",
                     "״במקום להתחיל מהסבר על Claude, בואו נתחיל מישיבת הנהלה.״")
          + "\n\nב-2018 גיליתי שאני חולה: שנה וחצי, 8 ניתוחים ו-4 סבבי כימו. את הלפטופ לקחתי לכל מקום, והמשכתי לעבוד וליצור גם בתוך הכימו. זה היה העוגן שלי.\n\nמה שעזר לי יכול לעזור גם לכם: לא מדעי המחשב, אלא כלים פשוטים שמחזקים תחושת מסוגלות. זו שיחה, לא הרצאה."})
S.append({"type": "raw", "html": demo_slide(),
          "notes": N(4, "זו הדגמה שלי: אני מריץ, הם צופים. הערכה עוד לא אצלם, מורידים אותה בשקף הבא. מצרפים לשיחה את שלושת קובצי הליבה מ-01-Core בלבד (לא מייל, לא Drive) ומדביקים את P01.", "״כמה זמן היה לוקח להכין טיוטה כזאת לבד? ועל מה עדיין לא הייתם סומכים?״",
                     "יש תשובה על המסך ודקה של דיון.", "״עכשיו נלמד להפוך את ההדגמה הזאת לדרך עבודה שאפשר לסמוך עליה.״",
                     "התשובה מתעכבת? פותחים את התוצר המוכן מ-workshop-kit/demo-backup.")
          + "\n\nלא חושפים עכשיו את הסתירה המתוכננת בנתונים. אם Claude מצא אותה, שואלים: איך יודעים שהוא צודק?"})
S.append({"type": "raw", "html": agenda28_slide(),
          "notes": N(2, "ארבע התחנות, ועכשיו כולם מורידים את ערכת התרגול (הכפתור בשקף) ופותחים את START-HERE.md. את שלושת הקבצים מההדגמה ב-01-Core הם יעלו בעצמם בשקף 16 ויבדקו בשקף 17.", "כל אחד רושם משימה אחת שחוזרת אצלו כל שבוע (בדף האישי בערכה או על נייר).", "כולם רשמו משימה.",
                     "״נתחיל בשאלה שכולם שואלים: למה Claude לפעמים ממציא?״")
          + "\n\nחלוקת זמנים: 1–4 עשר דקות · 5–11 עשרים · 12–17 עשרים וחמש · 18–19 רבע שעה · 20–21 רבע שעה · 22–26 עשרים · 27–28 רבע שעה. בפיגור: מקצרים הדגמה חיה ומראים תוצר מוכן, לא מוותרים על הבדיקה ועל התכנון האישי."})
S.append({"type": "raw", "html": llm_slide(),
          "notes": N(2, "דוגמת החתול.", "״אם לא מסרנו תאריך, מה עדיף שיקרה?״ (תשובה רצויה: שישאל או יסמן שחסר).", "מישהו ענה.",
                     "״ובמה בדיוק הוא כותב? בטוקנים.״")
          + "\n\nהמודל מחשב אילו המשכים מתאימים להקשר ובוחר אחד. ניסוח משכנע אינו הוכחה שהעובדה נכונה. זה מסביר את העיקרון, לא כל טעות."})
S.append({"type": "raw", "html": tokens_slide2(),
          "notes": N(2, "פירוק המשפט לטוקנים.", "שום דבר.", "הבינו שאין יחס קבוע.", "״וכמה טוקנים נכנסים לשיחה אחת?״")
          + "\n\nחמש מילים יכולות להפוך להרבה יותר מחמש יחידות טקסט. הפירוק תלוי בטקסט ובמודל. הספירה היא אומדן מכלי חיצוני (Lunary), לא מדידה של Claude. המסקנה המעשית: מתחילים מהמסמכים הרלוונטיים, לא מכל הארכיון."})
S.append({"type": "raw", "html": context28_slide(),
          "notes": N(3, "שלוש ההבחנות וצילום מד ההקשר.", "״האם 34% כאן אומר שנשארו לי 66% מהמנוי?״", "מישהו ענה ״לא״ והסביר.",
                     "״אז איך נותנים לו את מה שהוא צריך? מגדירים משימה טובה.״")
          + "\n\nהקיבולת תלויה במודל ובתוכנית (200K, 500K או 1M). בשיחות ארוכות Claude עשוי לסכם חלקים מוקדמים, ואין הבטחה שכל פרט יישמר."})
S.append({"type": "raw", "html": prompt_merged_slide(),
          "notes": N(3, "חמשת המרכיבים והשוואת שתי הבקשות.", "״מה ההבדל בין שתי הבקשות?״", "מישהו זיהה הקשר, מקור, ו״אל תכריע במקום הוועד״.",
                     "״והתשובה הראשונה שתקבלו? היא רק טיוטה.״")
          + "\n\nדוגמה נוספת אם יש זמן: פוסט לקהילה על מפגש זכויות. עמום: ״תכתוב פוסט״. מלא: מי כותב, לאיזה קהל, באיזה טון, ו״אם חסר תאריך שאל אותי״."})
S.append({"type": "raw", "html": feedback_slide(),
          "notes": N(3, "זה התרגול המעשי הראשון שלהם. ששה משפטי תיקון: כל שורה = בעיה נפוצה + המשפט שמתקן אותה.", "כל אחד פותח שיחה חדשה, מצרף את first-draft.md מתיקייה 04-My-Work וכותב ״זו טיוטה שקיבלתי לקראת ישיבה״. קוראים אותה: כללית, בלי מספרים ובלי מקורות. מעתיקים שורת תיקון אחת ושולחים. אחר כך עוד שורה באותה שיחה. בסוף משווים לטיוטה המקורית.",
                     "כמה משתתפים ראו שהטיוטה השתפרה אחרי שני תיקונים.", "״במקום לתקן כל פעם מחדש, נלמד את Claude מי אנחנו.״",
                     "מישהו לא מוצא את הקובץ? מעתיק את הפסקה מהמסך שלך (פותחים את first-draft.md ומקריאים או משתפים) ומדביק בשיחה.")
          + "\n\nדוגמה: שולחים קודם ״כללי מדי״ (Claude שואל שלוש שאלות, עונים בקצרה), ואחר כך ״נתון לא ברור״ (Claude יגיד שאין בטיוטה מקור למספרים). זה בסדר ואפילו טוב: רואים ש-Claude לא ממציא מקור שלא קיים.\n\nעד עכשיו (שקפים 1–8) הם רק צפו ודיברו. ההדגמה בשקף 3 הייתה שלך.\n\nהמסר: לא צריך פרומפט מושלם מההתחלה. צריך לדעת לתת פידבק."})
S.append({"type": "raw", "html": interview28_slide(),
          "notes": N(5, "הגרסה הקצרה (3 שאלות) כפעולה הראשית. המלאה (10 שאלות) להמשך בבית.",
                     "מעתיקים, עונים, עורכים את הסיכום ומסירים מידע אישי. שומרים ב-Settings > Your Claude > Instructions for Claude (בפריסה קודמת Settings > Account).",
                     "לרוב יש טיוטת הנחיות. לא כולם יסיימו, וזה בסדר.", "״כך זה נראה אצל שלושה תפקידים.״",
                     "אין גישה להגדרות? שומרים את הטיוטה בדף האישי בערכה.")})
S.append({"type": "raw", "html": roles_slide(),
          "notes": N(2, "שלוש הדוגמאות: קהילה, גיוס, הנהלה וכספים.", "״מה הייתם משנים אצלכם לפני שאתם שומרים?״", "שמענו שינוי אחד או שניים.",
                     "״עכשיו נעבור משיחה למשימה.״")
          + "\n\nבגיוס ובכספים: הפרדה בין נתון מקור לחישוב, מסמך ומיקום לכל נתון, ו״לא נמצא במקור״ כשאין. לא מכניסים להנחיות שמות של מטופלים, חברי קהילה או תורמים."})
S.append({"type": "raw", "html": icards_slide("איפה עובדים", f'משיחה {acc("לביצוע משימה")}', None, [
    icard("💬", "מתייעצים", "״מה חסר בהצעה?״ סיעור מוחות וחידוד מסרים.", 6, foot("התשובה היא השיחה", 6)),
    icard("🤝", "מאצילים", "״השווה את ההצעה לדרישות והכן טבלת פערים.״ Claude מתכנן, מבצע ומחזיר קובץ.", 1, foot("אותה שיחה, בלי להחליף מצב", 1),
          style="flex:1.3;box-shadow:0 0 0 4px var(--c1),0 18px 48px rgba(194,24,91,.22);").replace(
          '<span style="font-size:76px;line-height:1;">🤝</span>',
          '<div class="fx ac jb"><span style="font-size:76px;line-height:1;">🤝</span><span class="chip" style="background:var(--c1);color:#fff;font-size:24px;">⭐ כאן עובדים היום</span></div>', 1),
    icard("⚡", "בונים תוכנה", "Claude Code, כשצריך לפתח כלי. מצגות וקבצים לא דורשים אותו.", 5, foot("לשונית נפרדת", 5))],
    'מיון פשוט וניתוח סתירות הם לא אותה משימה. <span class="hi">בוחרים מודל לפי המורכבות ובודקים</span>.'),
          "notes": N(3, "שלוש צורות עבודה.", "שום דבר.", "ברור שלא צריך להחליף מצב.", "״לפני שמוסרים מסמכים, נחליט מה בכלל נכון למסור.״")
          + "\n\nבממשק המאוחד אין צורך לבחור מצב. אם בחשבון עדיין רואים Chat ו-Cowork בנפרד, בוחרים Cowork לעבודה עם קבצים. טבלת המודלים (Haiku, Sonnet, Opus, Fable) נמצאת בדף העזר, בלי הבטחה לזמינות."})
S.append({"type": "raw", "html": delegate_slide(),
          "notes": N(5, "תרגיל הבחירה: מקרה אחד בכל פעם.", "הקהל בוחר תשובה לפני הלחיצה. אחרי ההמלצה: ״מישהו בחר אחרת? למה?״",
                     "עברנו לפחות ארבעה מקרים.", "״ולמה יש גישה? אתם מחליטים.״")
          + "\n\nארבע השאלות מבוססות על מסגרת 4D של Anthropic: Delegation, Description, Discernment, Diligence. זו הצעת חלוקת אחריות לתרגול, לא הוראה רפואית, משפטית או מדיניות רשמית של חלאסרטן. לא מקלידים סיפורי מקרה אמיתיים."})
S.append({"type": "raw", "html": folders_safety_slide(),
          "notes": N(3, "מבנה התיקיות ומצבי ההרשאה.", "שום דבר.", "ברור: גיבוי, עותק, אישור ידני.", "״עכשיו נרכיב בקשה טובה למשימה.״")
          + "\n\nנותנים גישה רק לחומרים הדרושים. בסדנה עובדים על קבצים מדומים, ובאישור ידני (Manual) אם זמין. Auto נפרס כברירת מחדל ברוב התוכניות. אין הבטחה שכל מחיקה או פעולה תבקש אישור: גיבוי הוא ההגנה. תיקייה לא מגבילה קונקטורים וכלים אחרים. ״טיוטה בלבד״ היא הנחיה, לא מנגנון הרשאות. אין חובה לחבר מייל או לתת גישה למחשב."})
S.append({"type": "raw", "html": cowork_slide(),
          "notes": N(3, "הבונה: בוחרים אפשרות בכל שורה, והפרומפט משתנה.", "מדגימים צירוף בעייתי: ״ניתוח תקציב״ על בסיס ״משובים בלבד״. ״מה תשובה טובה תעשה?״",
                     "מישהו אמר: תסמן שחסר מקור.", "״עכשיו תורכם, עם שלושת הקבצים.״")
          + "\n\nכל צירוף מסתיים במגבלות: מקור לכל נתון, הסבר מה חסר, טיוטה בלבד. כפתור ההעתקה מעתיק את הצירוף הנוכחי."})
S.append({"type": "raw", "html": practice28_slide(),
          "notes": N(7, "שתי הודעות נפרדות: P03 ואז P04.", "מצרפים את שלושת הקבצים, שולחים P03, בודקים ש-Claude קרא את שלושתם ומאשרים. רק אז P04.",
                     "יש טבלה אצל רוב המשתתפים.", "״טבלה יפה. אבל איך יודעים שהיא נכונה?״",
                     "מי שכבר קיבל טבלה בפתיחה ממשיך ממנה. בעיה טכנית? מנתחים בזוגות את הדוגמה המוכנה מ-demo-backup.")
          + "\n\nהדגמת תיקון באמצע: ״עצור רגע. אל תדרג לפי מספר משתתפים בלבד. הצג גם עלות למשתתף ואיכות המשוב.״ לא מניחים שהמוצר עוצר מיוזמתו. לא חושפים כאן את הסתירה."})
S.append({"type": "raw", "html": verify_slide(),
          "notes": N(4, "שלוש ההבחנות וארבעת צעדי הבדיקה. ״חשיפת בדיקה״ רק בסוף.", "פותחים בעצמם שורה אחת בקובץ ומחשבים מספר אחד. מחפשים סתירה ופרט חסר.",
                     "מישהו מצא את 60 מול 72.", "״איך לא נצטרך להסביר את כל זה בכל שיחה? פרויקט.״")
          + "\n\nמפתח למנחה: חזרה לתעסוקה 3,000 מעל התקציב (700 למשתתף). מנטורינג 2,400 מתחת לתקציב, 760 לפי 60 או כ-633 לפי 72, בלי לבחור. תמיכה קהילתית אפס פער (400 למשתתף). סה״כ 148,000 מתוכנן, 148,600 ביצוע, חריגה 600. לא סוכמים אנשים בין תוכניות. אם Claude מצא הכול, לא ממציאים כשל: מדגימים אימות מוצלח."})
S.append({"type": "raw", "html": project28_slide(),
          "notes": N(8, "ארבעת הכרטיסים, והדגמה: פרויקט ״תכנון שנתי | תרגול״. מעלים את 01-board-minutes.md, 02-budget.csv, 03-feedback.csv מ-01-Core, ואת organization-and-values.md, approved-style-examples-fictional.md, program-summaries.md מ-02-Context. מדביקים את P06 בהוראות הפרויקט.", "״מה הייתם שמים במסמך ההחלטות המאושרות?״",
                     "ברור ההבדל בין זיכרון לבין מסמך מוסכם.", "״ומאיפה מגיע המידע בכלל?״",
                     "אין Project בחשבון? תיקייה והודעת פתיחה שמורה.")
          + "\n\nשיתוף רק אם זמין ומותר, לא משתפים באמת בהדגמה. פרויקט קלאסי ב-Team/Enterprise ניתן לשיתוף לפי מדיניות. Projects החדשים (בטא) פרטיים. השיחות של כל אחד נשארות פרטיות. זיכרון עשוי לפעול גם מחוץ לפרויקט, ו-Use account memory משפיע על ההפרדה. אין שיתוף ידע אוטומטי."})
S.append({"type": "raw", "html": sources_slide(),
          "notes": N(7, "מפת המקורות.", "כל אחד ממלא שורה אחת (התבנית בערכה: source-map-template.md).", "כמה שורות הוקראו.",
                     "״לפעמים המידע בחוץ. Claude כחוקר.״")
          + "\n\nConnector נותן גישה לפי הרשאה, ולפעמים גם כתיבה: בודקים אילו כלים אושרו. לא מבטיחים גרסה עדכנית בלי לבדוק תאריך ובעלים. אם המחקר החי איטי, מפעילים את P07 לקראת סוף השקף וממשיכים. תרגיל מדריך השפה (P11) בדף העזר."})
S.append({"type": "raw", "html": research_slide(),
          "notes": N(7, "Claude כחוקר ברשת: P07 מבקש ממנו למצוא קרנות למימון תוכנית חזרה לתעסוקה, עם קישור רשמי לכל אחת. הלקח: מה שהוא מצא צריך לאמת במקור.", "פותחים קישור רשמי אחד ומשווים זכאות ותאריך. ״מה כתוב במקור ומה רק הערכה שלנו?״",
                     "בדקנו מקור אחד לפחות.", "״ואיך מציגים את זה להנהלה?״",
                     "אין Research? חיפוש רגיל אם מותר, או שני הקולות הקוראים המדומים ב-03-Research-Fallback. החיפוש מתעכב? ממשיכים לשקף 21 וחוזרים רק לבדיקת המקור.")
          + "\n\nחזרה לתעסוקה היא מקרה מבחן, לא החלטה. לא מציגים גוף או מענק בדוי כאמיתי. אפס תוצאות תקפות זו תשובה לגיטימית."})
S.append({"type": "raw", "html": output_slide(),
          "notes": N(8, "סוגי התוצרים, והדגמה אחת: P08, דשבורד לאותן תוכניות.", "בודקים יחד את ארבע הבדיקות.", "המספרים בדשבורד זהים לטבלה והסתירה נראית.",
                     "״אם בכל חודש נצטרך להציג את אותם מדדים, מה כדאי שלא נצטרך להסביר מחדש?״",
                     "אין תצוגה אינטראקטיבית? טבלה מסודרת מספיקה. גיבוי: demo-backup.")
          + "\n\nמצגת רגילה אפשר ליצור גם בלי סקיל, ב-Claude Slides אם זמין."})
S.append({"type": "raw", "html": skills_intro_slide(),
          "notes": N(2, "מטפורת המתכון.", "שום דבר.", "ברור מה זה סקיל.", "״דוגמה קצרה שלי.״")
          + "\n\nמרכיבים: קלט ומקורות. שלבים: איך מעבדים. מבחן טעם: מה בודקים לפני שמגישים. אותו מתכון עוזר לשמור על עקביות, והתוצאה עדיין דורשת בדיקה. אפשר לבקש מטיוטה מוצלחת: ״הפוך את דרך העבודה הזו לסקיל חוזר, בלי פרטים אישיים או נתונים חד־פעמיים.״"})
S.append({"type": "raw", "html": skills_example_slide(),
          "notes": N(2, "תדריך הבוקר שלי (נתונים לדוגמה).", "שום דבר.", "—", "״חוזרים לתכנון השנתי: מוצאים, מתאימים או יוצרים?״")
          + "\n\n״תתחיל את היום שלי״ מפעיל מתכון. הגישה למייל, ליומן ולמשימות תלויה בחיבורים. חסר חיבור = ״אין גישה״, לא ״אין משימות״. לא מבטיחים לשתף את הסקיל בלי קישור מאושר ובדוק."})
S.append({"type": "raw", "html": find_slide(),
          "notes": N(3, "שלושת השלבים.", "שום דבר.", "—", "״נבנה יחד סקיל אחד.״")
          + "\n\nהתקנה (לדף העזר, לא לשקף): Plugins > Add > Upload plugin לקובץ ZIP, או Customize > Skills בגרסאות קודמות, לפי מה שזמין ומותר. צריך Code execution, ומדיניות הארגון עשויה להגביל. Find Skills הוא כלי גילוי בלבד, לא הוכחת בטיחות."})
S.append({"type": "raw", "html": handson28_slide(),
          "notes": N(8, "שני הצדדים, ואז הדגמת מנחה משותפת עם P09. אף אחד לא מתקין כלום בשקף הזה: אתה מדביק את P09, Claude בונה את הסקיל בשיחה, והקהל מציע כללים.", "כל משתתף מציע כלל אחד שייכנס למתכון.", "יש שלושה שקפי דוגמה: שאלת ההחלטה, השוואה עם פערי מידע, צעד הבא.",
                     "״איך יודעים שהסקיל באמת עובד?״", "מתעכב? מציגים את התוצר המקומי. אין התקנה? שומרים את המתכון כהוראה חוזרת.")
          + "\n\nלא דורשים שכולם יבנו ויתקינו סקיל מלא בשמונה דקות. Design מתוך השיחה אם זמין. לא מפרסמים ולא מעלים לוגו לא מאושר."})
S.append({"type": "raw", "html": test_schedule_slide(),
          "notes": N(5, "טבלת ששת המקרים, ואז P10 כדוגמה.", "מתרגלים שניים: נתון חסר, וקהל יעד שהשתנה.", "שני המקרים נבדקו.", "״עכשיו תורכם.״")
          + "\n\nתזמון: ענן לעומת מחשב מקומי (עם תיקייה מקומית צריך מחשב ער ו-Desktop פתוח), כלים שדורשים אישור עלולים לעכב, בודקים אזור זמן ומועד הריצה הבאה, ויודעים איפה משהים (Scheduled). לא מפעילים משימה אמיתית ולא מסתמכים על פקודת סלאש."})
S.append({"type": "raw", "html": plan_slide(),
          "notes": N(11, "שבע השאלות.", "3 דקות לבד, 4 בזוגות (אחד מסביר, השני מאתגר את הבדיקה), 4 דקות יחד על מקרה אחד.", "לכל אחד יש תשובה לשאלה 7.",
                     "״מה יש לכם עכשיו שלא היה לפני שעתיים?״")
          + "\n\nחוזרים למשימה שכל אחד רשם בשקף 4. לא אוספים תשובות ולא מבקשים מידע אישי. התבנית גם בערכה (my-workflow.md)."})
S.append({"type": "closing", "eyebrow": "בדיקה עצמית", "title": "מה יש לכם עכשיו *שלא היה לפני שעתיים*?",
          "points": [{"title": "הנחיות אישיות", "text": "יש לי טיוטה."},
                     {"title": "מקום לחומרים", "text": "תיקייה או פרויקט מסודר."},
                     {"title": "תוצר שבדקתי", "text": "בדקתי מספר אחד מול המקור."},
                     {"title": "תהליך שחוזר", "text": "זיהיתי אחד."},
                     {"title": "גבולות", "text": "אני יודע מה לא למסור ומי מאשר."},
                     {"title": "ניסיון לשבוע", "text": "בחרתי מתי."}],
          "note": "דף העזר וערכת התרגול: workshop-kit · בהצלחה!",
          "notes": N(4, "רשימת הבדיקה העצמית.", "״מה הדבר הראשון שאתם הולכים לעשות מחר בבוקר אחרת?״", "שמענו כמה תשובות.", "סיום ותודה.")
          + "\n\nזו בדיקה עצמית, לא הצהרה על הישגים. להזכיר את דף העזר ואת הערכה."})
assert len(S) == 28, len(S)
