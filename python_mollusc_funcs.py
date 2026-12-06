"""مولّد تلقائياً — مكتبة python_mollusc لـ APL.

مكتبة clamd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clamd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_MOLLUSC_FUNCS = {
    "كلامد_بوفير_تو_لونج_خطأ": "clamd.BufferTooLongError",
    "كلامد_ريسبونس_خطأ": "clamd.ResponseError",
    "كلامد_كلامد_خطأ": "clamd.ClamdError",
    "كلامد_كلامد_نيتورك_سوكيت": "clamd.ClamdNetworkSocket",
    "كلامد_كلامد_نيتورك_سوكيت_إحصاءات": "clamd.ClamdNetworkSocket.stats",
    "كلامد_كلامد_نيتورك_سوكيت_بينج": "clamd.ClamdNetworkSocket.ping",
    "كلامد_كلامد_نيتورك_سوكيت_ريلود": "clamd.ClamdNetworkSocket.reload",
    "كلامد_كلامد_نيتورك_سوكيت_سكان": "clamd.ClamdNetworkSocket.scan",
    "كلامد_كلامد_نيتورك_سوكيت_شوتدون": "clamd.ClamdNetworkSocket.shutdown",
    "كلامد_كلامد_نيتورك_سوكيت_فيرسيون": "clamd.ClamdNetworkSocket.version",
    "كلامد_كلامد_نيتورك_سوكيت_كونتسكان": "clamd.ClamdNetworkSocket.contscan",
    "كلامد_كلامد_نيتورك_سوكيت_مولتيسكان": "clamd.ClamdNetworkSocket.multiscan",
    "كلامد_كلامد_نيتورك_سوكيت_ينستريم": "clamd.ClamdNetworkSocket.instream",
    "كلامد_كلامد_ونيكس_سوكيت": "clamd.ClamdUnixSocket",
    "كلامد_كونيكتيون_خطأ": "clamd.ConnectionError",
}

PYTHON_MOLLUSC_CONSTS = {
    "كلامد_EICAR": "clamd.EICAR",
}

IMPORT_MODULES = ['clamd']
IMPORT_CHECK = r"(?<![\w.])(?:clamd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_MOLLUSC_HELP = [
    "# python_mollusc - مكتبة clamd للغة APL",
]

_PYTHON_MOLLUSC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_mollusc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_MOLLUSC_CONSTS:
        return PYTHON_MOLLUSC_CONSTS[word]
    if word in PYTHON_MOLLUSC_FUNCS:
        return PYTHON_MOLLUSC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_MOLLUSC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_MOLLUSC_TOKEN.sub(_python_mollusc_replace, text)
