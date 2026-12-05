# Spitfire — WWII dogfight simulator for Mac

![Outside view](screenshots/outside.png)

A realistic Spitfire LF Mk IX flight and dogfight simulator: full flight physics, the real cockpit, cannon and machine guns, AI enemies that fly by the textbook (and as pairs, with teamwork), and network play for up to 4 players on the same home Wi-Fi.

**[⬇ Download Spitfire.dmg (latest release)](https://github.com/agamlev/spitfire/releases/latest/download/Spitfire.dmg)**

Requires a Mac with Apple silicon (M1 or later) and macOS 13 Ventura or newer.

---

<div dir="rtl">

## עברית

סימולטור טיסה וקרבות אוויר ריאליסטי של ספיטפייר LF Mk IX: פיזיקת טיסה מלאה, תא טייס אמיתי, תותחים ומקלעים, ואויבי AI שטסים לפי תרגולות מוכרות (וגם בזוגות, עם עבודת צוות). אפשר גם לשחק ברשת עד 4 שחקנים על אותו Wi-Fi ביתי.

**דרישות:** מק עם שבב Apple (M1 ומעלה) ו־macOS 13 ומעלה.

### התקנה

1. מורידים את **[Spitfire.dmg](https://github.com/agamlev/spitfire/releases/latest/download/Spitfire.dmg)**.
2. פותחים את הקובץ וגוררים את **Spitfire** לתיקיית **Applications**.
3. **בפתיחה הראשונה** macOS יחסום את האפליקציה, כי היא לא חתומה אצל Apple. זה צפוי, ופותרים את זה פעם אחת:
   - פותחים את Spitfire פעם אחת. תופיע הודעת חסימה, לוחצים **Done**.
   - פותחים **הגדרות המערכת ← פרטיות ואבטחה**, גוללים למטה ולוחצים **Open Anyway** ליד Spitfire.
   - **או** בטרמינל: `xattr -dr com.apple.quarantine /Applications/Spitfire.app`
4. מעקב ראש עם המצלמה הוא אופציונלי. אם מאשרים גישה למצלמה, מזיזים את הראש כדי להסתכל מסביב בתא הטייס.

### משחק ברשת (עד 4 שחקנים)

כולם צריכים להיות על **אותו Wi-Fi** (לא רשת אורחים), ועם **אותה גרסה** של המשחק.

- **המארח:** לוחץ **HOST A GAME**. אם macOS שואל "לאפשר חיבורים נכנסים?", עונים **Allow**.
- **החברים:** לוחצים **JOIN A GAME** ובוחרים את המשחק מהרשימה, או מקלידים את הכתובת שמופיעה אצל המארח.
- **מצבי משחק** (המארח בוחר ולוחץ **START**):
  - **Together vs AI** — כולם יחד נגד גלים של אויבים, אויב אחד לכל שחקן או מספר שבוחרים.
  - **Two sides** — שתי קבוצות, כחול נגד אדום. המארח מעביר שחקן לקבוצה השנייה בלחיצה על התג שלו.
  - **Free for all** — כל אחד נגד כולם.
- המארח הוא מרכז המשחק, אז עדיף שזה יהיה המחשב החזק מביניכם. שחקן שמגיע באמצע נכנס ישר למשחק.

### מקשים עיקריים

| מקש | פעולה |
|---|---|
| W / S | הגה גובה: אף למטה / למעלה |
| A / D | גלגול שמאלה / ימינה |
| ← / → | הגה כיוון |
| ↑ / ↓ | מצערת |
| SPACE | ירי |
| F | מדפים |
| Z / C, Q / E | מבט לצדדים / למעלה ולמטה (V: קדימה) |
| Tab | מבט מבחוץ |
| H | מעקב ראש במצלמה |
| Backspace | המראה מחדש |
| ? או F2 | כל המקשים |

</div>

---

## English

### Install

1. Download **[Spitfire.dmg](https://github.com/agamlev/spitfire/releases/latest/download/Spitfire.dmg)**, open it and drag **Spitfire** to **Applications**.
2. The app is not notarized by Apple, so macOS blocks it the first time. Open it once and click **Done**. Then go to **System Settings → Privacy & Security** and click **Open Anyway**. Or, in Terminal: `xattr -dr com.apple.quarantine /Applications/Spitfire.app`.

### Network play (up to 4)

Everyone must be on the same Wi-Fi and run the same version.
- **Host:** click **HOST A GAME** (allow incoming connections if asked). Pick a mode, then press **START**: Together vs AI, Two sides (blue vs red) or Free for all.
- **Friends:** click **JOIN A GAME** and pick the game, or type the address the host's screen shows.

Press **?** or **F2** in the game for all the keys.

![Cockpit](screenshots/cockpit.png)

## Credits

- **Engine, gun, buffet and flap recordings:** from the FlightGear Supermarine Spitfire by Vivian Meazza, GNU GPL v2 or later. The originals and the script that prepares them are in [`sounds-source/`](sounds-source/).
- **Fonts:** Barlow, under the SIL Open Font License.
- **Graphics/windowing library:** [raylib](https://www.raylib.com), under the zlib license.

All licence texts are in [`licenses/`](licenses/).
