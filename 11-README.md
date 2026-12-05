# خطة مذاكرة في تقويمك | Study Plan to Calendar

## بالعربي
سكريبت بايثون صغير بيحوّل مواد الامتحانات ومواعيدها لجدول مذاكرة جاهز تفتحه في تقويم جوجل أو أبل أو أوتلوك (ملف `.ics`). بدون مكتبات.

**الاستخدام:**
1. اعمل ملف `subjects.csv` بالأعمدة: `subject,exam_date,hours_per_week` (شوف `subjects.example.csv`).
2. شغّل: `python3 study_plan.py subjects.csv --start 2027-01-02 --out study.ics`
3. استورد `study.ics` في التقويم.

اختيارات: `--days` أيام المذاكرة (الاثنين=٠ ... السبت=٥، الأحد=٦)، و`--hour` ساعة البداية.

## English
A small standard-library Python script that turns your subjects and exam dates into a study timetable you can import into Google Calendar, Apple Calendar or Outlook (`.ics`). Study blocks run on the days you pick until each exam, and each exam is added at 9:00.

**Use:** create `subjects.csv` with `subject,exam_date,hours_per_week` (see `subjects.example.csv`), run `python3 study_plan.py subjects.csv --start 2027-01-02 --out study.ics`, and import the file. Options: `--days` (Mon=0 ... Sat=5, Sun=6), `--hour`.

## More
🛍️ المتجر: https://satrwamashhad.gumroad.com
🌐 الموقع: https://sites.google.com/view/satrwmashhad/
🛍️ Store: https://satrwamashhad.gumroad.com
🌐 Website: https://sites.google.com/view/satrwmashhad/
(A printable student planner «مخطط الطالب» is on the store.)

License: MIT. See [LICENSE](LICENSE).
