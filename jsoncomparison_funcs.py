"""مولّد تلقائياً — مكتبة jsoncomparison لـ APL.

مكتبة jsoncomparison للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsoncomparison، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONCOMPARISON_FUNCS = {
    "جسونكومباريسون_إعداد_إعداد": "jsoncomparison.config.Config",
    "جسونكومباريسون_إعداد_إعداد_جلب": "jsoncomparison.config.Config.get",
    "جسونكومباريسون_إعداد_إعداد_ميرج": "jsoncomparison.config.Config.merge",
    "جسونكومباريسون_كومبار_كومبار": "jsoncomparison.compare.Compare",
    "جسونكومباريسون_كومبار_كومبار_بريبار": "jsoncomparison.compare.Compare.prepare",
    "جسونكومباريسون_كومبار_كومبار_تشيك": "jsoncomparison.compare.Compare.check",
    "جسونكومباريسون_كومبار_كومبار_ريبورت": "jsoncomparison.compare.Compare.report",
    "جسونكومباريسون_يجنور_يجنور": "jsoncomparison.ignore.Ignore",
    "جسونكومباريسون_يجنور_يجنور_ترانسفورم": "jsoncomparison.ignore.Ignore.transform",
    "جسونكومباريسون_يرورس_أنواع_نوت_يكوال": "jsoncomparison.errors.TypesNotEqual",
    "جسونكومباريسون_يرورس_خطأ": "jsoncomparison.errors.Error",
    "جسونكومباريسون_يرورس_خطأ_يكسبلين": "jsoncomparison.errors.Error.explain",
    "جسونكومباريسون_يرورس_قيم_نوت_يكوال": "jsoncomparison.errors.ValuesNotEqual",
    "جسونكومباريسون_يرورس_قيمة_نوت_فاوند": "jsoncomparison.errors.ValueNotFound",
    "جسونكومباريسون_يرورس_لينجثس_نوت_يكوال": "jsoncomparison.errors.LengthsNotEqual",
    "جسونكومباريسون_يرورس_مفتاح_نوت_يكسيست": "jsoncomparison.errors.KeyNotExist",
}

JSONCOMPARISON_CONSTS = {
}

IMPORT_MODULES = ['jsoncomparison', 'jsoncomparison.compare', 'jsoncomparison.config', 'jsoncomparison.errors', 'jsoncomparison.ignore']
IMPORT_CHECK = r"(?<![\w.])(?:jsoncomparison)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONCOMPARISON_HELP = [
    "# jsoncomparison - مكتبة jsoncomparison للغة APL",
]

_JSONCOMPARISON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsoncomparison_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONCOMPARISON_CONSTS:
        return JSONCOMPARISON_CONSTS[word]
    if word in JSONCOMPARISON_FUNCS:
        return JSONCOMPARISON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONCOMPARISON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONCOMPARISON_TOKEN.sub(_jsoncomparison_replace, text)
