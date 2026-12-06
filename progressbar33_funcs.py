"""مولّد تلقائياً — مكتبة progressbar33 لـ APL.

مكتبة progressbar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية progressbar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROGRESSBAR33_FUNCS = {
    "بروجريسبار_بروجريسبار_بروجريس_بار": "progressbar.progressbar.ProgressBar",
    "بروجريسبار_بروجريسبار_بروجريس_بار_التالي": "progressbar.progressbar.ProgressBar.next",
    "بروجريسبار_بروجريسبار_بروجريس_بار_بدء": "progressbar.progressbar.ProgressBar.start",
    "بروجريسبار_بروجريسبار_بروجريس_بار_بيرسينتاج": "progressbar.progressbar.ProgressBar.percentage",
    "بروجريسبار_بروجريسبار_بروجريس_بار_حدّث": "progressbar.progressbar.ProgressBar.update",
    "بروجريسبار_بروجريسبار_بروجريس_بار_فينيش": "progressbar.progressbar.ProgressBar.finish",
    "بروجريسبار_بروجريسبار_ونكنون_طول": "progressbar.progressbar.UnknownLength",
    "بروجريسبار_ويدجيتس_ETA": "progressbar.widgets.ETA",
    "بروجريسبار_ويدجيتس_ETA_حدّث": "progressbar.widgets.ETA.update",
    "بروجريسبار_ويدجيتس_ادابتيف_ETA": "progressbar.widgets.AdaptiveETA",
    "بروجريسبار_ويدجيتس_ادابتيف_ETA_حدّث": "progressbar.widgets.AdaptiveETA.update",
    "بروجريسبار_ويدجيتس_اعكس_بار": "progressbar.widgets.ReverseBar",
    "بروجريسبار_ويدجيتس_انيماتيد_ماركير": "progressbar.widgets.AnimatedMarker",
    "بروجريسبار_ويدجيتس_انيماتيد_ماركير_حدّث": "progressbar.widgets.AnimatedMarker.update",
    "بروجريسبار_ويدجيتس_بار": "progressbar.widgets.Bar",
    "بروجريسبار_ويدجيتس_بار_حدّث": "progressbar.widgets.Bar.update",
    "بروجريسبار_ويدجيتس_باونسينج_بار": "progressbar.widgets.BouncingBar",
    "بروجريسبار_ويدجيتس_باونسينج_بار_حدّث": "progressbar.widgets.BouncingBar.update",
    "بروجريسبار_ويدجيتس_بيرسينتاج": "progressbar.widgets.Percentage",
    "بروجريسبار_ويدجيتس_بيرسينتاج_حدّث": "progressbar.widgets.Percentage.update",
    "بروجريسبار_ويدجيتس_تيمير": "progressbar.widgets.Timer",
    "بروجريسبار_ويدجيتس_تيمير_حدّث": "progressbar.widgets.Timer.update",
    "بروجريسبار_ويدجيتس_تيمير_فورمات_وقت": "progressbar.widgets.Timer.format_time",
    "بروجريسبار_ويدجيتس_سيمبل_بروجريس": "progressbar.widgets.SimpleProgress",
    "بروجريسبار_ويدجيتس_سيمبل_بروجريس_حدّث": "progressbar.widgets.SimpleProgress.update",
    "بروجريسبار_ويدجيتس_فورمات_لابيل": "progressbar.widgets.FormatLabel",
    "بروجريسبار_ويدجيتس_فورمات_لابيل_حدّث": "progressbar.widgets.FormatLabel.update",
    "بروجريسبار_ويدجيتس_فورمات_وبداتابل": "progressbar.widgets.format_updatable",
    "بروجريسبار_ويدجيتس_كاونتير": "progressbar.widgets.Counter",
    "بروجريسبار_ويدجيتس_كاونتير_حدّث": "progressbar.widgets.Counter.update",
    "بروجريسبار_ويدجيتس_ملف_ترانسفير_سبيد": "progressbar.widgets.FileTransferSpeed",
    "بروجريسبار_ويدجيتس_ملف_ترانسفير_سبيد_حدّث": "progressbar.widgets.FileTransferSpeed.update",
    "بروجريسبار_ويدجيتس_ويدجيت": "progressbar.widgets.Widget",
    "بروجريسبار_ويدجيتس_ويدجيت_H_فيل": "progressbar.widgets.WidgetHFill",
    "بروجريسبار_ويدجيتس_ويدجيت_H_فيل_حدّث": "progressbar.widgets.WidgetHFill.update",
    "بروجريسبار_ويدجيتس_ويدجيت_حدّث": "progressbar.widgets.Widget.update",
}

PROGRESSBAR33_CONSTS = {
    "بروجريسبار_ويدجيتس_ETA_TIME_سينسيتيف": "progressbar.widgets.ETA.TIME_SENSITIVE",
    "بروجريسبار_ويدجيتس_ادابتيف_ETA_NUM_سامبليس": "progressbar.widgets.AdaptiveETA.NUM_SAMPLES",
    "بروجريسبار_ويدجيتس_ادابتيف_ETA_TIME_سينسيتيف": "progressbar.widgets.AdaptiveETA.TIME_SENSITIVE",
    "بروجريسبار_ويدجيتس_تيمير_TIME_سينسيتيف": "progressbar.widgets.Timer.TIME_SENSITIVE",
    "بروجريسبار_ويدجيتس_ملف_ترانسفير_سبيد_بريفيكسيس": "progressbar.widgets.FileTransferSpeed.PREFIXES",
    "بروجريسبار_ويدجيتس_ملف_ترانسفير_سبيد_فورمات": "progressbar.widgets.FileTransferSpeed.FORMAT",
    "بروجريسبار_ويدجيتس_ويدجيت_TIME_سينسيتيف": "progressbar.widgets.Widget.TIME_SENSITIVE",
}

IMPORT_MODULES = ['progressbar', 'progressbar.progressbar', 'progressbar.widgets']
IMPORT_CHECK = r"(?<![\w.])(?:progressbar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROGRESSBAR33_HELP = [
    "# progressbar33 - مكتبة progressbar للغة APL",
]

_PROGRESSBAR33_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _progressbar33_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROGRESSBAR33_CONSTS:
        return PROGRESSBAR33_CONSTS[word]
    if word in PROGRESSBAR33_FUNCS:
        return PROGRESSBAR33_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROGRESSBAR33_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROGRESSBAR33_TOKEN.sub(_progressbar33_replace, text)
