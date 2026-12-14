"""مولّد تلقائياً — مكتبة rookiepy لـ APL.

مكتبة rookiepy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rookiepy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROOKIEPY_FUNCS = {
    "روكيبي_إلى_كوكيجار": "rookiepy.to_cookiejar",
    "روكيبي_إلى_نيتسكاب": "rookiepy.to_netscape",
    "روكيبي_إنشاء_كوكي": "rookiepy.create_cookie",
    "روكيبي_روكيبي_أي_بروسير": "rookiepy.rookiepy.any_browser",
    "روكيبي_روكيبي_ارك": "rookiepy.rookiepy.arc",
    "روكيبي_روكيبي_براف": "rookiepy.rookiepy.brave",
    "روكيبي_روكيبي_تشروم": "rookiepy.rookiepy.chrome",
    "روكيبي_روكيبي_تشروميوم": "rookiepy.rookiepy.chromium",
    "روكيبي_روكيبي_تشروميوم_باسيد": "rookiepy.rookiepy.chromium_based",
    "روكيبي_روكيبي_حمّل": "rookiepy.rookiepy.load",
    "روكيبي_روكيبي_زين": "rookiepy.rookiepy.zen",
    "روكيبي_روكيبي_فيرسيون": "rookiepy.rookiepy.version",
    "روكيبي_روكيبي_فيريفوكس": "rookiepy.rookiepy.firefox",
    "روكيبي_روكيبي_فيريفوكس_باسيد": "rookiepy.rookiepy.firefox_based",
    "روكيبي_روكيبي_فيفالدي": "rookiepy.rookiepy.vivaldi",
    "روكيبي_روكيبي_ليبريولف": "rookiepy.rookiepy.librewolf",
    "روكيبي_روكيبي_وبيرا": "rookiepy.rookiepy.opera",
    "روكيبي_روكيبي_وبيرا_جكس": "rookiepy.rookiepy.opera_gx",
    "روكيبي_روكيبي_يدج": "rookiepy.rookiepy.edge",
}

ROOKIEPY_CONSTS = {
}

IMPORT_MODULES = ['rookiepy', 'rookiepy.rookiepy']
IMPORT_CHECK = r"(?<![\w.])(?:rookiepy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROOKIEPY_HELP = [
    "# rookiepy - مكتبة rookiepy للغة APL",
]

_ROOKIEPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rookiepy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROOKIEPY_CONSTS:
        return ROOKIEPY_CONSTS[word]
    if word in ROOKIEPY_FUNCS:
        return ROOKIEPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROOKIEPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROOKIEPY_TOKEN.sub(_rookiepy_replace, text)
