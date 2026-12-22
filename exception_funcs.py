"""مولّد تلقائياً — مكتبة exception لـ APL.

مكتبة exception للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية exception، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXCEPTION_FUNCS = {
    "مكتبة_استثناء_استثناء_خطأ": "exception.exception.exclude_error",
    "مكتبة_استثناء_برينت_خطأ": "exception.exception.print_error",
    "مكتبة_استثناء_هل_آخر_سطر": "exception.exception.is_last_line",
    "مكتبة_استثناء_هل_أول_سطر": "exception.exception.is_first_line",
    "مكتبة_استثناء_يكستراكت_يرورس": "exception.exception.extract_errors",
    "مكتبة_كلي_جلب_خيارات": "exception.cli.get_options",
    "مكتبة_كلي_مين": "exception.cli.main",
}

EXCEPTION_CONSTS = {
    "مكتبة_استثناء_MAX_LINE_طول": "exception.exception.MAX_LINE_LENGTH",
    "مكتبة_استثناء_ديليميتير_طول": "exception.exception.DELIMETER_LENGTH",
}

IMPORT_MODULES = ['exception', 'exception.cli', 'exception.exception']
IMPORT_CHECK = r"(?<![\w.])(?:exception)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXCEPTION_HELP = [
    "# exception - مكتبة exception للغة APL",
]

_EXCEPTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _exception_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXCEPTION_CONSTS:
        return EXCEPTION_CONSTS[word]
    if word in EXCEPTION_FUNCS:
        return EXCEPTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXCEPTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXCEPTION_TOKEN.sub(_exception_replace, text)
