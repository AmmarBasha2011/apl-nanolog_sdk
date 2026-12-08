"""مولّد تلقائياً — مكتبة nanolog_sdk لـ APL.

مكتبة nanolog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nanolog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NANOLOG_SDK_FUNCS = {
    "نانولوج_موك_سيرفير_موك_ريكويست_هاندلير": "nanolog.mock_server.MockRequestHandler",
    "نانولوج_موك_سيرفير_موك_ريكويست_هاندلير_دو_POST": "nanolog.mock_server.MockRequestHandler.do_POST",
    "نانولوج_موك_سيرفير_موك_ريكويست_هاندلير_سجل_ميساج": "nanolog.mock_server.MockRequestHandler.log_message",
    "نانولوج_هاندلير_نانو_سجل_هاندلير": "nanolog.handler.NanoLogHandler",
    "نانولوج_هاندلير_نانو_سجل_هاندلير_شوتدون": "nanolog.handler.NanoLogHandler.shutdown",
    "نانولوج_هاندلير_نانو_سجل_هاندلير_يميت": "nanolog.handler.NanoLogHandler.emit",
    "نانولوج_وركير_وركير": "nanolog.worker.Worker",
    "نانولوج_وركير_وركير_إيقاف": "nanolog.worker.Worker.stop",
    "نانولوج_وركير_وركير_شغّل": "nanolog.worker.Worker.run",
}

NANOLOG_SDK_CONSTS = {
    "نانولوج_موك_سيرفير_PORT": "nanolog.mock_server.PORT",
}

IMPORT_MODULES = ['nanolog', 'nanolog.handler', 'nanolog.mock_server', 'nanolog.worker']
IMPORT_CHECK = r"(?<![\w.])(?:nanolog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NANOLOG_SDK_HELP = [
    "# nanolog_sdk - مكتبة nanolog للغة APL",
]

_NANOLOG_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nanolog_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NANOLOG_SDK_CONSTS:
        return NANOLOG_SDK_CONSTS[word]
    if word in NANOLOG_SDK_FUNCS:
        return NANOLOG_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NANOLOG_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NANOLOG_SDK_TOKEN.sub(_nanolog_sdk_replace, text)
