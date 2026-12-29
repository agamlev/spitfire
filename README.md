# Spitfire — WWII dogfight simulator for Mac and Windows

![Outside view](screenshots/outside.png)

A realistic Spitfire LF Mk IX flight and dogfight simulator: full flight physics, the real cockpit, cannon and machine guns, AI enemies that fly by the textbook (and as pairs, with teamwork), a mission against a formation of bombers, a Lancaster escort over Normandy, patrols and free hunting along the front line, and network play for up to 4 players, on the same Wi-Fi or between homes with Tailscale.

**[⬇ Mac: Spitfire.dmg](https://github.com/agamlev/spitfire/releases/latest/download/Spitfire.dmg)** · **[⬇ Windows: Spitfire-Windows.zip (first version, beta)](https://github.com/agamlev/spitfire/releases/latest/download/Spitfire-Windows.zip)**

Two maps: an English countryside, or the real land round Kibbutz Gat in Israel, with hills, roads, trees and buildings. Pick `Map` when you choose the mission, or in the lobby when you host.

Mac: Apple silicon (M1 or later) and macOS 13 Ventura or newer. Windows: 64-bit Windows 10 or 11 with an OpenGL 3.3 graphics card. Macs and PCs can play together.

---

<div dir="rtl">

## עברית

סימולטור טיסה וקרבות אוויר ריאליסטי של ספיטפייר LF Mk IX: פיזיקת טיסה מלאה, תא טייס אמיתי, תותחים ומקלעים, ואויבי AI שטסים לפי תרגולות מוכרות (וגם בזוגות, עם עבודת צוות), ומשימה נגד מבנה מפציצים. יש גם משימת ליווי של לנקסטרים מעל נורמנדי, פטרולים וציד חופשי לאורך קו החזית, ומשחק ברשת עד 4 שחקנים, על אותו Wi-Fi או בין בתים שונים עם Tailscale.

**שתי מפות:** כפר אנגלי, או הארץ האמיתית סביב קיבוץ גת, עם גבעות, כבישים, עצים ומבנים. בוחרים `Map` יחד עם המשימה, או בלובי כשמארחים משחק.

**חמש משימות לטיסה לבד** (`FLY ALONE`): **Dogfight**, קרב מול יריב אחד עד ארבעה (ב־**Your aircraft** אפשר לבחור לטוס במסרשמיט Bf 109 במקום בספיטפייר, עם תא טייס משלו: כוונת Revi ומחוונים גרמניים, ותותח 30 מ"מ), או **Bombers**, שישה מפציצים בגובה 25,000 רגל. תותחן שנפגע מפסיק לירות, והכיוון שלו נשאר פתוח לתקיפה. למפציצים אפשר לצאת לבד, כמוביל של שלישייה, או כמספר 2 או 3 מאחורי מוביל. **Escort**: ליווי שמונה לנקסטרים להפצצת הגשרים בקרנטן. **Patrol**: פטרול מעל החזית בספיטפייר נגד שטוקות, או במסרשמיט 109 נגד מוסקיטו שטסים נמוך מעל הים. **Hunt**: ציד חופשי לאורך קו החזית, עם נ"מ מתחת. מי שמעמיק מדי לצד השני, מזניקים נגדו מטוסי קרב. בכל המשימות אפשר לצאת לבד, להוביל, או לטוס אחרי מפקד ממוחשב.

**מפה על הברך:** לוחצים **M** במשימות מעל נורמנדי או מעל קיבוץ גת. הבקרה אומרת ליד איזה כפר ראו את האויב, ומחפשים אותו על המפה. העיגול הכחול מראה בערך איפה הייתם כשפתחתם אותה.

![המפה](screenshots/map.png)

**דרישות:** מק עם שבב Apple (M1 ומעלה) ו־macOS 13 ומעלה, או Windows 10/11 (64 ביט) עם כרטיס מסך שתומך ב־OpenGL 3.3. מק ו־Windows יכולים לשחק יחד.

### התקנה

1. מורידים את **[Spitfire.dmg](https://github.com/agamlev/spitfire/releases/latest/download/Spitfire.dmg)**.
2. פותחים את הקובץ וגוררים את **Spitfire** לתיקיית **Applications**.
3. **בפתיחה הראשונה** macOS יחסום את האפליקציה, כי היא לא חתומה אצל Apple. זה צפוי, ופותרים את זה פעם אחת:
   - פותחים את Spitfire פעם אחת. תופיע הודעת חסימה, לוחצים **Done**.
   - פותחים **הגדרות המערכת ← פרטיות ואבטחה**, גוללים למטה ולוחצים **Open Anyway** ליד Spitfire.
   - **או** בטרמינל: `xattr -dr com.apple.quarantine /Applications/Spitfire.app`
4. מעקב ראש עם המצלמה הוא אופציונלי. אם מאשרים גישה למצלמה, מזיזים את הראש כדי להסתכל מסביב בתא הטייס.

### התקנה ב־Windows (גרסה ראשונה, בטא)

1. מורידים את **[Spitfire-Windows.zip](https://github.com/agamlev/spitfire/releases/latest/download/Spitfire-Windows.zip)** ופותחים אותו (Extract All).
2. לוחצים פעמיים על **Spitfire.exe** שבתוך התיקייה. הקובץ צריך להישאר ליד התיקייה `data`.
3. **בפתיחה הראשונה** ייתכן ש־Windows יציג "Windows protected your PC", כי המשחק לא חתום. לוחצים **More info** ואז **Run anyway**.
4. במשחק ברשת, Windows ישאל על חומת האש. מאשרים **Private networks**.
5. **מעקב ראש במצלמה** (חדש ב־1.10, עוד לא נבדק על מחשב Windows אמיתי): **Settings ← Look around ← Camera**. בפעם הראשונה נפתח כיול קצר, שמזהה גם אם המצלמה מראה תמונת מראה. **N** מחליף מצלמה. לא צריך להתקין כלום, והתמונות לא נשמרות ולא נשלחות. אפשר גם להסתכל מסביב עם העכבר: **Mouse** באותה שורה.

### משחק ברשת (עד 4 שחקנים)

כולם צריכים **אותה גרסה** של המשחק, ולהיות על **אותו Wi-Fi** (לא רשת אורחים) או מחוברים ב־Tailscale.

**בין בתים שונים:** כל אחד מתקין את [Tailscale](https://tailscale.com) ומתחבר. המארח משתף את המחשב שלו עם החבר ([רשימת המחשבים](https://login.tailscale.com/admin/machines) ← Share), והחבר מאשר את ההזמנה. בלובי של המארח מופיעה כתובת Tailscale עם כפתור **COPY**. שולחים אותה לחבר, והוא מדביק אותה ב־**JOIN A GAME**.

- **המארח:** לוחץ **HOST A GAME**. אם macOS שואל "לאפשר חיבורים נכנסים?", עונים **Allow**.
- **החברים:** לוחצים **JOIN A GAME** ובוחרים את המשחק מהרשימה, או מקלידים את הכתובת שמופיעה אצל המארח.
- **מצבי משחק** (המארח בוחר ולוחץ **START**):
  - **Bombers** — כולם יחד נגד שישה מפציצים, עם או בלי ליווי של מסרשמיטים 109 (**Their escort**). כשכולם למטה, מגיעים שישה חדשים. לליווי כל השחקנים צריכים גרסה 1.5 ומעלה. כדי שתותחני המפציצים יפסיקו לירות כשפוגעים בהם, כולם צריכים 1.9.
  - **Escort** — כולם יחד מלווים את הלנקסטרים. כשהמשימה נגמרת היא מתחילה מחדש אחרי חצי דקה. ב־**Players ← Two sides** מתחלקים לשני צדדים: צד אחד מלווה את הלנקסטרים בספיטפיירים, והצד השני טס במסרשמיטים 109 וצריך לעצור אותם. המארח לוחץ על התג של כל שחקן (SPIT / 109). לשני צדדים כל השחקנים צריכים גרסה 1.6 ומעלה.
  - **Patrol** ו־**Hunt** — אותן משימות מעל החזית כמו בטיסה לבד, כולם יחד. כל השחקנים צריכים גרסה 1.15.
  - **Your leader ← Computer** — בכל משחק שבו כולם באותו צד, מפקד ממוחשב מוביל אתכם. כל השחקנים צריכים 1.15.
  - **Vs fighters** — כולם יחד נגד גלים של מטוסי קרב, אויב אחד לכל שחקן או מספר שבוחרים.
  - **Two sides** — שתי קבוצות, כחול נגד אדום. המארח מעביר שחקן לקבוצה השנייה בלחיצה על התג שלו.
  - **Free for all** — כל אחד נגד כולם. עם חבר אחד זה דו־קרב.
- מי שנופל חוזר לאוויר לבד אחרי כמה שניות.
- **Esc** אצל המארח מחזיר את כולם ללובי, בלי להתנתק. חבר שלוחץ Esc יוצא לבד.
- המארח הוא מרכז המשחק, אז עדיף שזה יהיה המחשב החזק מביניכם. שחקן שמגיע באמצע נכנס ישר למשחק.

### מקשים עיקריים

| מקש | פעולה |
|---|---|
| W / S | הגה גובה: אף למטה / למעלה |
| A / D | גלגול שמאלה / ימינה |
| ← / → | הגה כיוון |
| ↑ / ↓ | מצערת |
| SPACE | ירי |
| 8 | עכבר כסטיק: הזזה = סטיק, קליק ימני = מרכז, קליק שמאלי = ירי (9 / 0 רגישות) |
| Settings ← Look around ← Mouse | מבט בעכבר: הזזה = מבט, קליק ימני = קדימה, קליק שמאלי = ירי (9 / 0 רגישות) |
| M | המפה על הברך |
| , / . | טרים הגה כיוון (עד 1.10 זה היה M / ,) |
| O | כיתובים ליד מטוסים |
| F | מדפים |
| Z / C, Q / E | מבט לצדדים / למעלה ולמטה (V: קדימה) |
| Tab | מבט מבחוץ |
| H | מעקב ראש במצלמה (ב־Windows: מצלמה או עכבר, מה שהיה בשימוש לאחרונה) |
| Shift (לחוץ) | זום וכיוון עדין |
| Settings ← Sensitivity | הרגישות של כל מקש ושל העכבר, בנפרד לטיסה, לכיוון (Shift) ולתנועה עדינה (Alt), עם סטיק לניסוי |
| N | יריב חדש, או התחלה מחדש של משימת המפציצים |
| Backspace | בטיסה לבד: חזרה לבחירת המשימה. ברשת: חזרה מיד לאוויר |
| ? או F2 | כל המקשים |

</div>

---

## English

### Install

1. Download **[Spitfire.dmg](https://github.com/agamlev/spitfire/releases/latest/download/Spitfire.dmg)**, open it and drag **Spitfire** to **Applications**.
2. The app is not notarized by Apple, so macOS blocks it the first time. Open it once and click **Done**. Then go to **System Settings → Privacy & Security** and click **Open Anyway**. Or, in Terminal: `xattr -dr com.apple.quarantine /Applications/Spitfire.app`.

### Windows (first version, beta)

1. Download **[Spitfire-Windows.zip](https://github.com/agamlev/spitfire/releases/latest/download/Spitfire-Windows.zip)**, extract it and double-click **Spitfire.exe** (keep it next to the `data` folder).
2. If Windows shows "Windows protected your PC" (the game is not signed), click **More info → Run anyway**.
3. For network play, allow **Private networks** when the firewall asks.
4. **Head tracking with the camera** (new in 1.10, not yet tried on a real Windows PC): **Settings → Look around → Camera**. The first time, a short calibration opens; it also finds out if your camera shows a mirror picture. **N** changes to the next camera. Nothing to install, and the pictures are neither stored nor sent. Or look around with the mouse: **Mouse** in the same row.

### Flying alone

Click **FLY ALONE** and choose a mission. **Dogfight:** one to four enemy fighters; under **Your aircraft** you can fly a Messerschmitt Bf 109 instead of the Spitfire, with its own cockpit (Revi gunsight, German instruments) and a 30 mm cannon. **Bombers:** six bombers at 25,000 ft. A gunner who is hit stops firing, which leaves his side open to attack; fly alone, lead a flight of three, or fly as No. 2 or No. 3 behind a leader. **Escort:** protect eight Lancasters on their way to the bridges at Carentan. **Patrol:** guard the front in a Spitfire against Stukas, or fly a 109 against Mosquitos coming in low over the sea. **Hunt:** roam along the front line, with flak below; go too deep and fighters are sent up after you. In every mission you can fly alone, lead, or follow a computer leader.

**The map on your knee:** press **M** over Normandy or Kibbutz Gat. The controller says near which village the enemy was seen; find it on the map. The blue ring shows roughly where you were when you opened it.

![The map](screenshots/map.png)

### Network play (up to 4)

Everyone must run the same version, and be on the same Wi-Fi or connected with Tailscale.
- **Between homes:** everyone installs [Tailscale](https://tailscale.com) and signs in. The host shares his computer with the friend ([machine list](https://login.tailscale.com/admin/machines) → Share) and the friend accepts. The host's lobby shows a Tailscale address with a **COPY** button; the friend pastes it in **JOIN A GAME**.
- **Host:** click **HOST A GAME** (allow incoming connections if asked). Pick a mode, then press **START**: Bombers (all of you against six bombers, with or without their escort of Messerschmitt 109s; for the escort everyone needs version 1.5 or newer, and for gunners who fall silent when hit, 1.9), Escort (all of you protect the Lancasters; or **Players → Two sides**: one side escorts them in Spitfires, the other flies Messerschmitt 109s and has to stop them. The host clicks each player's SPIT / 109 badge; everyone needs version 1.6 or newer), Patrol and Hunt (the front-line missions, all together; everyone needs 1.15), Vs fighters (all of you against waves of fighters), Two sides (blue vs red) or Free for all (with one friend: a duel). When all of you are on one side, **Your leader → Computer** gives you a computer leader (everyone needs 1.15). Whoever goes down is back in the air a few seconds later.
- **Friends:** click **JOIN A GAME** and pick the game, or type the address the host's screen shows.
- **Esc** from the host takes everyone back to the lobby, still connected. A friend who presses Esc leaves by himself.

**Mouse as the stick:** choose `Stick: Mouse` in **Settings**, or press **8** in flight. Moving the mouse moves the stick and it stays where you leave it; right click = back to centre, left click = fire, **9 / 0** = sensitivity.

**Mouse to look around:** choose `Look around: Mouse` in **Settings**. Right click = look ahead, left click = fire, **9 / 0** = sensitivity.

Hold **Shift** to zoom and aim finely. Press **?** or **F2** in the game for all the keys.

**Sensitivity:** in **Settings → Sensitivity** you set how fast each key and the mouse move the controls, separately for flying, for aiming (Shift held) and for fine movement (Alt held). A stick on that screen lets you try the values before you fly.

![Cockpit](screenshots/cockpit.png)

![Bf 109 cockpit](screenshots/cockpit-109.png)

## Credits

- **Engine recordings:** made from the sound tracks of "Hahnweide Vintage Air Show 2011 - [Supermarine Spitfire](https://commons.wikimedia.org/wiki/File:Hahnweide_Vintage_Air_Show_2011_-_Supermarine_Spitfire.ogv)" and "- [Messerschmitt Bf-109](https://commons.wikimedia.org/wiki/File:Hahnweide_Vintage_Air_Show_2011_-_Messerschmitt_Bf-109.ogv)" by LEJ.approach/dvldi, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); cut, looped and levelled for the game.
- **Gun recordings:** [autocannon](https://freesound.org/people/qubodup/sounds/854186/) and [.50 machine gun](https://freesound.org/people/qubodup/sounds/183656/) by qubodup on Freesound, CC0.
- **Buffet and flap recordings:** from the FlightGear Supermarine Spitfire by Vivian Meazza, GNU GPL v2 or later (as were the engine and guns up to version 1.7).
- The original recordings and the script that prepares them are in [`sounds-source/`](sounds-source/).
- **Head tracking on Windows:** [YuNet](https://github.com/ShiqiYu/YuNet) (libfacedetection) by Shiqi Yu, 3-clause BSD, slightly changed, finds the face; the face landmark model of [MediaPipe](https://github.com/google-ai-edge/mediapipe) by Google, Apache License 2.0, converted to another file format, follows it.
- **Fonts:** Barlow, under the SIL Open Font License.
- **Graphics/windowing library:** [raylib](https://www.raylib.com), under the zlib license.
- **Map of Kibbutz Gat and the land round it:** heights from NASA SRTM (public domain). Ground colours from Copernicus Sentinel-2 pictures of 18 February 2026 ([open archive on AWS](https://registry.opendata.aws/sentinel-2-l2a-cogs/)); contains modified Copernicus Sentinel data 2026, adjusted for the game. Where trees, scrub and crops grow: [ESA WorldCover](https://esa-worldcover.org) 10 m 2021 v200, © ESA WorldCover project / contains modified Copernicus Sentinel data (2021) processed by the ESA WorldCover consortium, CC BY 4.0, adapted. Roads, railways, buildings, woods, orchards, sports pitches and reservoirs © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, Open Database Licence (ODbL).
- **Map of Carentan and the Normandy coast:** the same sources as the Gat map; contains modified Copernicus Sentinel data 2021 and 2025, adjusted for the game. Details in the game's `data/maps/normandy/CREDITS.md`.
- **Radio voices:** AI-generated with OpenAI text-to-speech.
- **Windows build:** compiled with [mingw-w64](https://www.mingw-w64.org); its runtime start-up code is under the Zope Public License 2.1.

All licence texts are in [`licenses/`](licenses/).
