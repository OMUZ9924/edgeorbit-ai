# Script vidéo de démonstration — 2 minutes (EdgeOrbit AI / AgroOrbit)

> Format : 1920×1080, 30 fps, enregistrement d'écran + voix off.
> Musique : libre de droits, volume −20 dB sous la voix.
> Sous-titres : incrustés (FR) — fichier .srt séparé si la plateforme l'exige.

## Plan de tournage (0:00 → 2:00)

| # | Timecode | À l'écran | Voix off (FR) |
|---|----------|-----------|---------------|
| 1 | 0:00–0:12 | Écran titre : logo EdgeOrbit AI + « Prototype testable TRL 6 — Réponse à استكمال النموذج الأولي » | « Bonjour, je suis Maamar Arbouz, fondateur d'EdgeOrbit AI. En réponse à votre demande de complément, voici notre prototype testable — que vous pouvez utiliser vous-même, sans compte et sans installation. » |
| 2 | 0:12–0:30 | Ouverture de `demo.html` dans un navigateur vierge (barre d'adresse visible). Défilement jusqu'au bouton « LANCER LA DÉMO ÉVALUATEUR » | « J'ouvre le fichier joint dans un navigateur classique. Aucune inscription : la démo s'exécute intégralement en local, comme le produit embarqué. » |
| 3 | 0:30–0:55 | Onglet ② AgroOrbit : sélection de la parcelle Mitidja (31SDA), glissement du curseur de seuil de 0,40 → 0,55, clic sur « Lancer l'inférence locale ». Zoom sur la carte CWSI recalculée et les 4 KPI | « Voici la fonction cœur : à partir de données Sentinel-2 réelles — ici la tuile 31SDA du 22 octobre 2026 sur la Mitidja — je fais varier le seuil d'asservissement… la carte de stress hydrique se recalcule en direct, la consigne de la pompe est mise à jour en moins de 45 millisecondes. » |
| 4 | 0:55–1:15 | Clic « SMS عربي » puis « SMS Français » : affichage des deux messages. Clic « Export CSV » puis « Rapport PDF » (aperçu imprimable) | « L'agriculteur reçoit directement la consigne par SMS, en arabe ou en français. Le comité peut exporter la prescription au format CSV ou générer un rapport PDF signé de ses propres paramètres. » |
| 5 | 1:15–1:35 | Onglet ③ NewSpace : glissement du curseur de super-résolution 2× → 16×, zoom sur les métriques (écart de flux, poids/tuile, gain downlink, PSNR) | « Le même moteur, appliqué à l'espace : reconstruction de tuiles 10 mètres à partir de constats VIIRS 500 mètres, avec conservation du flux radiométrique — c'est l'argument de réduction de bande passante présenté au dossier INNOspace Masters. » |
| 6 | 1:35–1:50 | Onglet ④ Matériel : BOM et trame MODBUS en direct, puis onglet ⑤ : badges SILA/FMIA, HyperSpace Jump, GIZ, INNOspace Masters, QR codes | « Le boîtier TRL 6 coûte moins de 80 dollars en composants et consomme moins de 2,5 watts. Toutes nos reconnaissances internationales — SILA, HyperSpace Jump, GIZ, INNOspace Masters — sont listées et sourcées dans le dossier. » |
| 7 | 1:50–2:00 | Écran final : logo + coordonnées + QR code vers la démo en ligne | « EdgeOrbit AI — l'IA en orbite et sur le terrain. Merci de votre attention ; je reste à votre disposition pour une démonstration en direct. » |

## النسخة العربية (نص التعليق الصوتي، للتسجيل بالعربية الفصحى أو الدارجة الجزائرية)

1. (0:00–0:12) « مرحبًا، أنا معمر أربوز، مؤسس EdgeOrbit AI. ردًا على طلبكم باستكمال النموذج الأولي، هذا نموذجنا الأولي القابل للاختبار — يمكنك تجربته بنفسك دون حساب أو تثبيت. »
2. (0:12–0:30) « أفتح الملف المرفق في متصفح عادي. لا تسجيل مطلوب: العرض يعمل محليًا بالكامل، تمامًا كالمنتج المدمج. »
3. (0:30–0:55) « هذه هي الوظيفة الأساسية: انطلاقًا من بيانات Sentinel-2 حقيقية — هنا البلاطة 31SDA بتاريخ 22 أكتوبر 2026 على سهل المتيجة — أغيّر عتبة التحكم… فتُحسب خريطة الإجهاد المائي مباشرةً، ويُحدَّث أمر المضخة في أقل من 45 مللي ثانية. »
4. (0:55–1:15) « يتلقى المزارع الأمر مباشرة عبر رسالة SMS بالعربية أو الفرنسية. ويمكن للجنة تصدير الوصفة بصيغة CSV أو توليد تقرير PDF بمعاييرها الخاصة. »
5. (1:15–1:35) « المحرك نفسه مطبق على الفضاء: إعادة بناء بلاطات 10 أمتار من رصدات VIIRS بدقة 500 متر مع حفظ التدفق الإشعاعي — وهذا ما قدمناه في ملف INNOspace Masters. »
6. (1:35–1:50) « تكلفة الوحدة TRL 6 أقل من 80 دولارًا واستهلاكها أقل من 2.5 واط. جميع تقديراتنا الدولية — SILA وHyperSpace Jump وGIZ وINNOspace Masters — مذكورة وموثقة في الملف. »
7. (1:50–2:00) « EdgeOrbit AI — الذكاء الاصطناعي في المدار وفي الميدان. شكرًا لحسن متابعتكم؛ ونبقى رهن إشارتكم لعرض مباشر. »

## Conseils d'enregistrement

- Enregistrez l'écran à 1920×1080 (OBS Studio, gratuit) ; curseur visible, zoom 150 % sur les KPI au timecode 0:40.
- Réalisez le geste 3 (glissement du seuil) lentement — c'est la preuve du recalcul en direct.
- Ne modifiez pas les chiffres à l'écran : ils proviennent des données réelles embarquées (`s2_data.json`).
- Export : H.264, ≤ 25 Mo, nom de fichier `demo_video.mp4`.
