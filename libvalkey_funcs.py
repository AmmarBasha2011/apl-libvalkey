"""مولّد تلقائياً — مكتبة libvalkey لـ APL.

مكتبة libvalkey للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libvalkey، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBVALKEY_FUNCS = {
    "ليبفالكي_بروتوكول_خطأ": "libvalkey.ProtocolError",
    "ليبفالكي_ريبلي_خطأ": "libvalkey.ReplyError",
    "ليبفالكي_ريدير": "libvalkey.Reader",
    "ليبفالكي_ريدير_جيتس": "libvalkey.Reader.gets",
    "ليبفالكي_ريدير_جيتماكسبوف": "libvalkey.Reader.getmaxbuf",
    "ليبفالكي_ريدير_سيتماكسبوف": "libvalkey.Reader.setmaxbuf",
    "ليبفالكي_ريدير_ضبط_ينكودينج": "libvalkey.Reader.set_encoding",
    "ليبفالكي_ريدير_طول": "libvalkey.Reader.len",
    "ليبفالكي_ريدير_فيد": "libvalkey.Reader.feed",
    "ليبفالكي_ريدير_يملك_بيانات": "libvalkey.Reader.has_data",
    "ليبفالكي_ليبفالكي_باك_كوماند": "libvalkey.libvalkey.pack_command",
    "ليبفالكي_ليبفالكي_خطأ": "libvalkey.LibvalkeyError",
}

LIBVALKEY_CONSTS = {
}

IMPORT_MODULES = ['libvalkey', 'libvalkey.libvalkey']
IMPORT_CHECK = r"(?<![\w.])(?:libvalkey)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBVALKEY_HELP = [
    "# libvalkey - مكتبة libvalkey للغة APL",
]

_LIBVALKEY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libvalkey_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBVALKEY_CONSTS:
        return LIBVALKEY_CONSTS[word]
    if word in LIBVALKEY_FUNCS:
        return LIBVALKEY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBVALKEY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBVALKEY_TOKEN.sub(_libvalkey_replace, text)
