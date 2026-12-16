# Writes workshop-kit/participant-guide.md from prompts.py and packs the participant ZIP.
import os, zipfile
from prompts import P, FIXES, PLAN_QS, SKILL_TESTS
K = '../workshop-kit'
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
     "## ששה משפטים לשיפור תשובה", "", "| מה קרה | מה להעתיק |", "|---|---|"]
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
