"""مولّد تلقائياً — مكتبة mozversion لـ APL.

مكتبة mozversion للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozversion، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZVERSION_FUNCS = {
    "موزفيرسيون_موزفيرسيون_جلب_فيرسيون": "mozversion.mozversion.get_version",
    "موزفيرسيون_موزفيرسيون_فيرسيون": "mozversion.mozversion.Version",
    "موزفيرسيون_موزفيرسيون_فيرسيون_جلب_جيكو_معلومات": "mozversion.mozversion.Version.get_gecko_info",
    "موزفيرسيون_موزفيرسيون_كلي": "mozversion.mozversion.cli",
    "موزفيرسيون_موزفيرسيون_لوكال_فيرسيون": "mozversion.mozversion.LocalVersion",
    "موزفيرسيون_موزفيرسيون_لوكال_فيرسيون_تشيك_لوكاتيون": "mozversion.mozversion.LocalVersion.check_location",
    "موزفيرسيون_موزفيرسيون_لوكال_فينيك_فيرسيون": "mozversion.mozversion.LocalFennecVersion",
    "موزفيرسيون_موزفيرسيون_لوكال_فينيك_فيرسيون_جلب_جيكو_معلومات": "mozversion.mozversion.LocalFennecVersion.get_gecko_info",
    "موزفيرسيون_يرورس_اب_نوت_فاوند_خطأ": "mozversion.errors.AppNotFoundError",
    "موزفيرسيون_يرورس_ريموت_اب_نوت_فاوند_خطأ": "mozversion.errors.RemoteAppNotFoundError",
    "موزفيرسيون_يرورس_فيرسيون_خطأ": "mozversion.errors.VersionError",
    "موزفيرسيون_يرورس_لوكال_اب_نوت_فاوند_خطأ": "mozversion.errors.LocalAppNotFoundError",
}

MOZVERSION_CONSTS = {
}

IMPORT_MODULES = ['mozversion', 'mozversion.errors', 'mozversion.mozversion']
IMPORT_CHECK = r"(?<![\w.])(?:mozversion)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZVERSION_HELP = [
    "# mozversion - مكتبة mozversion للغة APL",
]

_MOZVERSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozversion_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZVERSION_CONSTS:
        return MOZVERSION_CONSTS[word]
    if word in MOZVERSION_FUNCS:
        return MOZVERSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZVERSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZVERSION_TOKEN.sub(_mozversion_replace, text)
