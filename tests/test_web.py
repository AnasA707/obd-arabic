"""The generated web lookup must embed the full dataset and stay self-contained."""

import json
import re
from pathlib import Path

from obd_arabic import load_codes

ROOT = Path(__file__).resolve().parent.parent
HTML = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")


def test_web_page_is_arabic_rtl_and_self_contained():
    assert 'lang="ar"' in HTML
    assert 'dir="rtl"' in HTML
    # No external dependencies: no CDN scripts, stylesheets, or fonts.
    # Local PWA companions (manifest/icon in the same folder) are allowed.
    assert not re.search(r'<script[^>]+src=', HTML)
    assert not re.search(r'<link[^>]+href="https?://', HTML)
    assert 'href="manifest.webmanifest"' in HTML
    assert "لا تغني عن دليل" in HTML  # disclaimer


def test_web_page_embeds_every_code():
    match = re.search(r"const DATA = (\[.*?\]);", HTML, re.S)
    assert match, "embedded dataset not found; run scripts/build_web.py"
    embedded = json.loads(match.group(1))
    assert {record["code"] for record in embedded} == {
        record["code"] for record in load_codes()
    }


def test_pwa_companions_exist_and_cache_the_page():
    manifest = json.loads((ROOT / "docs" / "manifest.webmanifest").read_text(encoding="utf-8"))
    assert manifest["lang"] == "ar" and manifest["dir"] == "rtl"
    assert manifest["display"] == "standalone"
    sw = (ROOT / "docs" / "sw.js").read_text(encoding="utf-8")
    assert "index.html" in sw and "caches.open" in sw
    assert (ROOT / "docs" / "icon.svg").exists()
    # Registration is HTTPS-only so opening the file directly still works.
    assert 'location.protocol === "https:"' in HTML


def test_creative_web_features() -> None:
    html = HTML
    for marker in [
        "معالج الأعراض", "إرشاد لا تشخيص",  # symptom wizard
        "تحليل عدة أكواد", "multiHints",  # multi-code analyser
        "فك ردود ELM327", "decodeElm",  # client-side ELM327 decoder
        "مذاكرة واختبار", "makeQuiz",  # student quiz
        "لوحة الأكواد", "dashboardCounts",  # dashboard
        "تقريري التشخيصي", "@media print", "window.print",  # printable report
        "obd-favs", "obd-history", "obd-report",  # localStorage state
        "location.hash",  # shareable code links
        "CHECKLISTS", "قائمة فحص الإطار المجمد",  # embedded checklists
        "مستكشف السيارة", "svg.car", "SYSTEM_GUIDES",  # car explorer
        "كود اليوم", "codeOfDay", "تحدي اليوم", "updateStreak", "obd-streak",
        "بطاقات مذاكرة", "makeFlashcard", "flashCard",
        "قارن كودين", "compareCodes",
        "بحث صوتي", "SpeechRecognition", "ar-SA",
        "محاكاة محول ELM327", "demoElmText", "ليست اتصالا حقيقيا",
        "navigator.share",
        "مسار تعلم", "LESSONS", "lessonProgress", "obd-lessons",  # learning path
        "شجرة تشخيص", "TREES", "treeNode", "إرشاد لا تشخيص نهائي",
        "بطاقة عمل ورشة", "jobCard", "maskVinText",  # workshop job card
        "flashcardDeck", "طباعة البطاقات", "ورقة مذاكرة",  # printable deck
        "makeQuizForSystem", "اختبار مصغر",  # per-system mini-quiz
        "obd-theme", "data-theme", "الوضع الليلي",  # dark mode toggle
        "skip", "prefers-reduced-motion", "focus-visible",  # accessibility
        "makeLessonQuiz", "scoreLessonQuiz", "LESSON_PASS_PERCENT",  # lesson quizzes
        "completionSummary", "ليس شهادة رسمية", "obd-lesson-quiz",
        "makeSession", "sessionToJob", "obd-sessions", "حفظ الجلسة",  # sessions
        "كراجي", "garageStats", "weeklyChallenge", "obd-garage-board",  # garage
        "لوحة محلية على هذا الجهاز فقط",
        "GLOSSARY", "searchGlossary", "glossaryTermsForRecord", "مسرد المصطلحات",
        "searchCodes", "moreBtn", "عرض المزيد",  # lazy search
        "beforeinstallprompt", "installBtn", "ثبّت التطبيق",  # PWA install
        "gradeSrs", "srsDueQueue", "srsStats", "obd-srs", "مراجعة متباعدة",
        "exportProgress", "validateProgress", "PROGRESS_KEYS", "نسخة احتياطية",
        "makeExam", "examAnswerKey", "وضع المعلم", "مفتاح الإجابة",
        "ليس اختبارا رسميا", "page-break",
        "DIALECT_ALIASES", "dialectMatches", "بواجي", "بلف الحرارة",
        "طرمبة بنزين", "دبة التلوث", "جرّب بالعامية",
        "tooSimilar", "textSimilarity", "examExplanations", "ورقة الشرح",
        "CASES", "caseById", "حالات تدريبية", "ليست حالات عملاء حقيقية",
        "اكشف الخطوة التالية",
        "SIM_SCENARIOS", "simulateLive", "محاكي البيانات الحية",
        "حقن أعطال", "simGauges",
        "makeCaseQuiz", "scoreCaseQuiz", "اختبار الحالة",  # case quiz
        "freezeSnapshot", "snapshotToJob", "لقطة إطار مجمد",  # snapshot export
        "makeGuessRound", "scoreGuess", "خمّن العطل", "obd-guess",  # game
        "speechTextForCode", "pickArabicVoice", "speechSynthesis",
        "استمع للشرح بالعربية",  # Arabic TTS
        "GUESS_LEVELS", "guessLevel", "guessTimed", "وضع مؤقت",  # game levels/timer
        "speechTextForLesson", "استمع لملخص الدرس والدليل",  # lesson TTS
        "foldArabic", "editDistance", "fuzzyWordMatch", "نتائج تقريبية",  # fuzzy search
        "dailyGuessRound", "dailyGuessStatus", "جولة اليوم", "obd-daily-guess",
        "didYouMean", "هل تقصد", "didYouMean",  # suggestions
        "makeDuel", "duelAnswer", "تحدي لاعبين", "obd-duel",  # 2-player quiz
        "duelRematch", "duelQuestionFor", "duelSystem", "مباراة إعادة",
        "recordDailyGuess", "dailyStreak", "dailyShareText",
        "obd-daily-history", "دون كشف الإجابة",  # daily streak/share
        "posterData", "posterShareText", "posterPattern", "طباعة الملصق",
        "ليست رمز QR",  # printable poster, decorative pattern only
        "best3", "seriesWinner", "الأول إلى 3 انتصارات", "duelFormat",
        "posterDailyData", "posterDailyShareText", "ملصق كود اليوم",
        "makeTournament", "recordTournamentMatch", "tournamentMatch",
        "بطولة الأسبوع", "obd-tournament",  # weekly local bracket
        "tourSize", "tourName8", "ربع النهائي", "8 لاعبين",  # 8-player bracket
        "weekCodes", "posterWeekData", "posterWeekShareText",
        "ملصق أكواد الأسبوع", "posterWeekBtn",  # week codes archive poster
        "recordChampion", "championStats", "obd-champions",
        "سجل أبطال الأسابيع", "الأكثر تتويجا",  # champion history
        "monthCodes", "posterMonthData", "posterMonthShareText",
        "تقويم أكواد الشهر", "posterMonthBtn",  # month calendar poster
        "seasonStandings", "ترتيب الموسم",  # season standings
        "yearCodes", "posterYearData", "posterYearShareText",
        "تقويم أكواد السنة", "posterYearBtn",  # year calendar poster
        "seasonShareText", "seasonShareBtn", "مشاركة ترتيب الموسم",
        "posterSeasonData", "seasonPosterBtn", "طباعة ملصق ترتيب الموسم",
        "posterChampionData", "posterChampionShareText",
        "championPosterBtn", "طباعة ملصق بطل الموسم",  # champion poster
        "hallOfFame", "hallShareText", "hallShareBtn", "قاعة المشاهير", "نقاط القاعة",
        "posterHallData", "hallPosterBtn", "طباعة ملصق قاعة المشاهير",
        "achievementWall", "achievementWallShareText", "wallShareBtn",
        "جدار الإنجازات", "مشاركة جدار الإنجازات", "الهدف التالي",
        "posterAchievementData", "wallPosterBtn", "طباعة ملصق الإنجازات",
        "wallProgressExport", "wallExportBtn", "تصدير تقدم الجدار",
        "wallProgressImport", "wallImportSummary", "wallImportBtn",
        "استيراد تقدم الجدار",
        "wallCompare", "wallCompareText", "مقارنة الجدارين",
        "wallCompareShareText", "posterWallCompareData",
        "wallCompareShareBtn", "wallComparePosterBtn",
        "مشاركة مقارنة الجدارين", "طباعة ملصق مقارنة الجدارين",
        "wallCompareHistoryAdd", "wallCompareHistoryText",
        "wallHistoryBtn", "سجل مقارنات الجدارين",
        "wallHistoryShareText", "wallHistoryClear",
        "wallHistoryShareBtn", "wallHistoryClearBtn",
        "مشاركة سجل المقارنات", "مسح سجل المقارنات",
        "posterWallHistoryData", "wallHistoryPosterBtn",
        "wallHistoryBestStreak", "wallHistoryStreakText",
        "wallHistoryStreakBtn", "أطول سلسلة تقدم",
        "wallHistoryStreakShareText", "posterWallStreakData",
        "wallHistoryStreakShareBtn", "wallHistoryStreakPosterBtn",
        "wallStreakMilestones", "wallStreakMilestonesText",
        "wallHistoryStreakMilestonesBtn", "معالم سلسلة التقدم",
        "wallStreakMilestonesShareText", "posterWallStreakMilestonesData",
        "wallStreakMilestonesShareBtn", "wallStreakMilestonesPosterBtn",
        "wallMilestoneCountdown", "wallMilestoneCountdownText",
        "wallMilestoneCountdownBtn", "العد التنازلي للمعلم القادم",
        "wallMilestoneCountdownShareText",
        "posterWallMilestoneCountdownData",
        "wallMilestoneCountdownShareBtn",
        "wallMilestoneCountdownPosterBtn",
        "مشاركة العد التنازلي", "طباعة ملصق العد التنازلي",
        "wallMilestoneDatesText", "wallMilestoneDatesBtn",
        "wallMilestoneDatesShareText",
        "posterWallMilestoneDatesData",
        "wallMilestoneDatesShareBtn",
        "wallMilestoneDatesPosterBtn",
        "wallMilestoneDatesExport", "wallMilestoneDatesExportBtn",
        "تصدير تواريخ المعالم JSON",
        "wallMilestoneDatesImport", "wallMilestoneDatesCompareText",
        "wallMilestoneDatesImportBtn", "استيراد تواريخ معالم زميل JSON",
        "مقارنة تواريخ معالم السلسلة",
        "wallMilestoneDatesCompareShareText",
        "posterWallMilestoneDatesCompareData",
        "wallMilestoneDatesCompareShareBtn",
        "wallMilestoneDatesComparePosterBtn",
        "مشاركة مقارنة تواريخ المعالم",
        "wallMilestoneDatesHistoryAdd",
        "wallMilestoneDatesHistoryText",
        "wallMilestoneDatesHistoryShareText",
        "wallMilestoneDatesHistoryClear",
        "wallMilestoneDatesHistoryBtn",
        "wallMilestoneDatesHistoryShareBtn",
        "wallMilestoneDatesHistoryClearBtn",
        "سجل مقارنات تواريخ المعالم",
        "مشاركة سجل مقارنات التواريخ",
        "مسح سجل مقارنات التواريخ",
        "posterWallMilestoneDatesHistoryData",
        "wallMilestoneDatesHistoryPosterBtn",
        "طباعة ملصق سجل مقارنات التواريخ",
        "wallMilestoneDatesHistoryBestStreak",
        "wallMilestoneDatesHistoryStreakText",
        "wallMilestoneDatesHistoryStreakBtn",
        "أطول سلسلة أسبقية بالتواريخ",
        "wallMilestoneDatesHistoryStreakShareText",
        "posterWallMilestoneDatesHistoryStreakData",
        "wallMilestoneDatesHistoryStreakShareBtn",
        "wallMilestoneDatesHistoryStreakPosterBtn",
        "مشاركة سلسلة الأسبقية بالتواريخ",
        "طباعة ملصق سلسلة الأسبقية بالتواريخ",
        "wallMilestoneDatesStreakMilestones",
        "wallMilestoneDatesStreakMilestonesText",
        "wallMilestoneDatesStreakMilestonesShareText",
        "posterWallMilestoneDatesStreakMilestonesData",
        "wallMilestoneDatesStreakMilestonesBtn",
        "wallMilestoneDatesStreakMilestonesShareBtn",
        "wallMilestoneDatesStreakMilestonesPosterBtn",
        "معالم سلسلة الأسبقية بالتواريخ",
        "مشاركة معالم سلسلة الأسبقية بالتواريخ",
        "طباعة ملصق معالم سلسلة الأسبقية بالتواريخ",
        "wallMilestoneDatesStreakMilestonesExport",
        "wallMilestoneDatesStreakMilestonesImport",
        "wallMilestoneDatesStreakMilestonesCompareText",
        "wallMilestoneDatesStreakMilestonesExportBtn",
        "wallMilestoneDatesStreakMilestonesImportBtn",
        "تصدير معالم سلسلة الأسبقية JSON",
        "استيراد معالم سلسلة أسبقية زميل JSON",
        "wallMilestoneDatesStreakMilestonesCompareShareText",
        "posterWallMilestoneDatesStreakMilestonesCompareData",
        "wallMilestoneDatesStreakMilestonesCompareShareBtn",
        "wallMilestoneDatesStreakMilestonesComparePosterBtn",
        "wallMilestoneDatesStreakMilestonesCompareHistoryAdd",
        "wallMilestoneDatesStreakMilestonesCompareHistoryText",
        "wallMilestoneDatesStreakMilestonesCompareHistoryBtn",
        "posterWallMilestoneDatesStreakMilestonesCompareHistoryData",
        "wallMilestoneDatesStreakMilestonesCompareHistoryPosterBtn",
        "طباعة ملصق سجل مقارنات معالم السلسلة",
        "wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakText",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakBtn",
        "أطول سلسلة تقدم بمعالم السلسلة",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakShareText",
        "posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakData",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakShareBtn",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakPosterBtn",
        "مشاركة سلسلة تقدم معالم السلسلة",
        "طباعة ملصق سلسلة تقدم معالم السلسلة",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestones",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesText",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesShareText",
        "posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesData",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesBtn",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesShareBtn",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesPosterBtn",
        "معالم سلسلة تقدم معالم السلسلة",
        "مشاركة معالم سلسلة تقدم معالم السلسلة",
        "طباعة ملصق معالم سلسلة تقدم معالم السلسلة",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesExport",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesImport",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareText",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesExportBtn",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesImportBtn",
        "تصدير معالم سلسلة تقدم معالم السلسلة JSON",
        "استيراد معالم سلسلة تقدم زميل JSON",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareShareText",
        "posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareData",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareShareBtn",
        "wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesComparePosterBtn",
        "مشاركة مقارنة معالم سلسلة تقدم معالم السلسلة",
        "طباعة ملصق مقارنة معالم سلسلة تقدم معالم السلسلة",
        "مقارنة معالم سلسلة تقدم معالم السلسلة",
        "سجل مقارنات معالم سلسلة الأسبقية",
        "مشاركة مقارنة معالم سلسلة الأسبقية",
        "طباعة ملصق مقارنة معالم سلسلة الأسبقية",
        "طباعة ملصق مقارنة تواريخ المعالم",
        "مشاركة تواريخ المعالم", "طباعة ملصق تواريخ المعالم",
        "تواريخ تحقيق المعالم", "محققة في",
        "مشاركة معالم السلسلة", "طباعة ملصق معالم السلسلة",
        "مشاركة سلسلة التقدم", "طباعة ملصق سلسلة التقدم",
        "طباعة ملصق سجل المقارنات",
        # season standings share text
    ]:
        assert marker in html, marker
    # Still self-contained: no external scripts/styles.
    assert "<script src" not in html
    assert 'rel="stylesheet"' not in html
