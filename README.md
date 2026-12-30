# StudentHub — Course Search CLI

נקודת ההתחלה של **תרגיל 4** (הנדסת פיתוח מערכות, אריאל תשפ"ז).
זה הקוד שבו סיימנו את המעבדה: STU-201 (תיקון הקריסה) ו-STU-202 (מחיר לכל קורס).

## הרצה
```bash
uv venv
.venv\Scripts\activate        # Windows  (Linux/Mac: source .venv/bin/activate)
uv pip install -r requirements.txt
python main.py
pytest -q                       # all tests should pass
```

## מבנה
| קובץ | אחריות |
|---|---|
| `data.py` | הנתונים (קורסים, מחירים, דרישות קדם) |
| `services.py` | `CourseService`: קטלוג הקורסים |
| `strategies.py` | אסטרטגיות תמחור (Strategy Pattern) |
| `exporters.py` | ייצוא CSV/HTML (Template Method Pattern) |
| `student.py` | מחלקת `Student` |
| `main.py` | ממשק שורת פקודה |
| `test_*.py` | בדיקות PyTest |

## מה נשאר בספרינט
- **STU-203**: עגלת קניות (`ShoppingService`)
- **STU-204**: CI ב-GitHub Actions, תבנית PR ו-Definition of Done

הפרטים בקובץ התרגיל.

## הוראות הרצה ובדיקות

```bash
uv venv
uv pip install -r requirements.txt
pytest -v
```
*(ב-Windows PowerShell ללא הפעלת הסביבה: `.venv\Scripts\pytest -v`)*

## Working Agreement (הסכם עבודה בצוות)
- לא עובדים ולא דוחפים ישירות ל-`main` — לכל כרטיס פותחים ענף נפרד (`feature/<KEY>-...` או `ci/<KEY>-...`).
- משתמשים במפתח האמיתי מ-Jira ב-Commits (`Conventional Commits`), למשל: `feat(cart): add ShoppingService [ST-1]`.
- כל Pull Request עובר Code Review של השותף/ה (לפחות הערה מהותית אחת → תיקון → Approve) לפני מיזוג.
- ממזגים רק כשה-CI ירוק ✅.
- תקשורת יומית (Daily ב-Thread) והחלטות טכניות מתועדות ב-Slack (`#team-shirel-avishay`).
- מעדכנים סטטוסים ב-Jira (`To Do → In Progress → Done`).

## Definition of Done (DoD)
כרטיס נחשב "גמור" רק כאשר:
1. כל קריטריוני הקבלה מכוסים בבדיקות `pytest` אוטומטיות.
2. כל הבדיקות (חדשות וקיימות) עוברות מקומית וב-GitHub Actions (✅).
3. הקוד עומד בעקרונות עיצוב (SRP, DI, Strategy) וללא בדיקות שנמחקו.
4. תבנית ה-PR מלאה (כולל סעיף AI ודיון Slack אם רלוונטי).
5. בוצע Code Review, התיקונים נדחפו וניתן Approve.
6. ה-PR מוזג ל-`main` והכרטיס הוזז ל-`Done` ב-Jira.