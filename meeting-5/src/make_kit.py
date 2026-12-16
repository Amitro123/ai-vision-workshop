# Writes workshop-kit/participant-guide.md from prompts.py and packs the participant ZIP.
import os, csv, zipfile, glob, html as H
import markdown
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

NOTE = "תרגול בלבד | נתונים מדומים, אינם נתוני חלאסרטן"
TABLES = {
    "02-budget": (["מזהה שורה", "תוכנית", "תקופה", "תקציב מתוכנן (ש״ח)", "ביצוע (ש״ח)", "משתתפים לפי דוח תקציב", "הערה"],
                  [["B1", "חזרה לתעסוקה", "רבעון 3 2026", 60000, 63000, 90, NOTE],
                   ["B2", "מנטורינג", "רבעון 3 2026", 48000, 45600, 60, NOTE],
                   ["B3", "תמיכה קהילתית", "רבעון 3 2026", 40000, 40000, 100, NOTE]]),
    "03-feedback": (["מזהה שורה", "תוכנית", "תקופה", "ציון ממוצע (מתוך 5)", "מספר משיבים", "תמה כללית (להמחשה)", "הערה"],
                    [["F1", "חזרה לתעסוקה", "רבעון 3 2026", 4.6, 54, "ליווי מעשי בכתיבת קורות חיים והכנה לראיונות", NOTE],
                     ["F2", "מנטורינג", "רבעון 3 2026", 4.8, 12, "קשר אישי עם מנטור שעבר תהליך דומה", NOTE],
                     ["F3", "תמיכה קהילתית", "רבעון 3 2026", 4.3, 80, "תחושת שייכות ומפגשים קבועים", NOTE]]),
}
from prompts import P, FIXES, PLAN_QS, SKILL_TESTS
K = '../workshop-kit'
V = f'{K}/00-Read-First'
os.makedirs(V, exist_ok=True)
for name, (hdr, rows) in TABLES.items():
    # BOM so Excel opens the Hebrew correctly; Claude reads it too
    with open(f'{K}/01-Core/{name}.csv', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow(hdr); w.writerows(rows)
    wb = Workbook(); ws = wb.active; ws.title = name[3:]; ws.sheet_view.rightToLeft = True
    ws.append(hdr); [ws.append(r) for r in rows]
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="C2185B"); c.alignment = Alignment(wrap_text=True, vertical="center")
    for col, wdt in zip("ABCDEFG", [11, 16, 14, 18, 16, 20, 44]): ws.column_dimensions[col].width = wdt
    wb.save(f'{V}/{name}.xlsx')
o = ["# דף עזר למשתתפים · מפגש 5: Claude כשותף עבודה", "",
     "> חומרי התרגול מדומים ואינם נתוני חלאסרטן. לא מעלים מידע אמיתי על חברי קהילה, תורמים או מטופלים.", "",
     "## בקצרה", "",
     "1. מתחילים מהשאלה: מה אני רוצה לקבל, לאיזה מידע Claude זקוק, ומה נשאר באחריותי?",
     "2. התשובה הראשונה היא טיוטה. משפרים אותה בהודעות המשך.",
     "3. לכל מספר: מקור. מה שחסר מסומן, לא מנוחש.",
     "4. פותחים את המקור בעצמנו לפני שסומכים על תוצר.",
     "5. Claude מכין, אנחנו בודקים ומאשרים.", "",
     "## איך מתחילים", "",
     "- **בדפדפן:** פותחים שיחה ב-claude.ai, מצרפים את שלושת הקבצים מ-`01-Core` (סמל הצירוף ליד תיבת ההודעה) ומדביקים פרומפט.",
     "- **ב-Claude Desktop:** אפשר גם לתת גישה לתיקייה מקומית. עובדים על עותק, עם גיבוי.",
     "- **הנחיות אישיות:** Settings > Your Claude > Instructions for Claude (בפריסה קודמת: Settings > Account).",
     "- **התקנת סקיל מ-ZIP:** Plugins > Add > Upload plugin. בגרסה קודמת: Customize > Skills > + > Upload a skill. דורש Code execution, ומדיניות הארגון עשויה להגביל.", "",
     "## ששה משפטים לשיפור תשובה", "", "תרגול (שקף 9): פותחים שיחה חדשה, מצרפים את `04-My-Work/first-draft.md`, שולחים שורת תיקון אחת ואז עוד אחת, ומשווים לטיוטה המקורית.", "", "| מה קרה | מה להעתיק |", "|---|---|"]
o += [f"| {a} | {b} |" for a, b in FIXES]
o += ["", "## בנק הפרומפטים", ""]
for pid, (t, txt) in P.items():
    o += [f"### {pid} · {t}", "", "```text", txt, "```", ""]
o += ["## בדיקת תוצר", "", "| בודקים | איך |", "|---|---|",
      "| מקור | פותחים את השורה בקובץ שממנה נלקח מספר אחד |",
      "| חישוב | מחשבים בעצמכם מספר אחד |",
      "| סתירה | יש שני מקורות שאומרים דבר שונה? |",
      "| חוסר | מה לא צוין, ומה זה משנה בהמלצה? |",
      "| הבחנה | מה כתוב במקור, מה חישוב שלנו, ומה פרשנות שדורשת החלטה? |", "",
      "## בדיקת סקיל לפני שימוש חוזר", "", "| קלט לבדיקה | הסימן להצלחה |", "|---|---|"]
o += [f"| {a} | {b} |" for a, b in SKILL_TESTS]
o += ["", "## דף תכנון אישי", ""] + [f"{i}. {q}" for i, q in enumerate(PLAN_QS, 1)]
o += ["", "## תרגיל בונוס: מדריך שפה", "", "השתמשו ב-P11 עם הקובץ `02-Context/approved-style-examples-fictional.md`. התוצר הוא תרגיל בלבד, לא מדריך רשמי של העמותה.", "",
      "## בחירת מודל (למתעניינים)", "",
      "נקודות פתיחה לניסוי, לא הבטחה לזמינות: מיון וחילוץ שדות מהרבה מסמכים דומים: Haiku. ניסוח וסינתזה שוטפת: Sonnet. ניתוח מורכב של סתירות ותלויות: Opus. אם זמין ונדרש ניתוח מורכב במיוחד: Fable.", "",
      "## להמשך", "",
      "- [Claude 101](https://academy.claude.com/courses/claude-101)",
      "- [AI Fluency for nonprofits](https://academy.claude.com/courses/ai-fluency-for-nonprofits)",
      "- [Introduction to Claude Cowork](https://academy.claude.com/courses/introduction-to-claude-cowork)",
      "- [Claude Cowork ו-Chat הם Claude אחד](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)",
      "- [שימוש בטוח ב-Cowork](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely)",
      "- [סקילים ב-Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)", ""]
open(f'{K}/participant-guide.md', 'w', encoding='utf-8').write("\n".join(o))
CSS = ("body{font-family:Arial,Heebo,sans-serif;max-width:900px;margin:40px auto;padding:0 24px;line-height:1.7;color:#2B2326;background:#FFF7FA}"
       "h1,h2,h3{color:#8E3B63}table{border-collapse:collapse;width:100%}td,th{border:1px solid #FFB3CF;padding:6px 10px;text-align:right}"
       "th{background:#FBE6EE}blockquote{border-right:4px solid #C2185B;margin:0;padding:6px 14px;background:#fff}"
       "pre{white-space:pre-wrap;background:#fff;border:1px solid #FFB3CF;padding:12px;border-radius:8px;direction:rtl;text-align:right;unicode-bidi:plaintext}"
       "code{unicode-bidi:plaintext}")
for md in sorted(glob.glob(f'{K}/**/*.md', recursive=True)):
    if 'demo-backup' in md: continue
    rel = os.path.relpath(md, K).replace(os.sep, '__')[:-3]
    body = markdown.markdown(open(md, encoding='utf-8').read(), extensions=['tables', 'fenced_code'])
    title = H.escape(os.path.basename(md))
    open(f'{V}/{rel}.html', 'w', encoding='utf-8').write(
        f'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>')

z = f'{K}/workshop-kit-participants.zip'
if os.path.exists(z): os.remove(z)
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
    for root, _, files in os.walk(K):
        if 'demo-backup' in root: continue
        for f in sorted(files):
            if f.endswith('.zip'): continue
            full = os.path.join(root, f)
            zf.write(full, os.path.join('workshop-kit', os.path.relpath(full, K)))
print(zipfile.ZipFile(z).namelist())
