"""مولّد تلقائياً — مكتبة microclaw_streams لـ APL.

مكتبة microclaw_streams للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية microclaw_streams، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MICROCLAW_STREAMS_FUNCS = {
    "ميكروكلاو_ستريمس_سبيكير_ريسيت_ينتيروبتيد": "microclaw_streams.speaker.reset_interrupted",
    "ميكروكلاو_ستريمس_سبيكير_سي": "microclaw_streams.speaker.say",
    "ميكروكلاو_ستريمس_سبيكير_قسّم_سينتينسيس": "microclaw_streams.speaker.split_sentences",
    "ميكروكلاو_ستريمس_سبيكير_هل_ينتيروبتيد": "microclaw_streams.speaker.is_interrupted",
    "ميكروكلاو_ستريمس_كلاود_جلب_سيسيون_يد": "microclaw_streams.claude.get_session_id",
    "ميكروكلاو_ستريمس_كلاود_سيند_إلى_كلاود": "microclaw_streams.claude.send_to_claude",
    "ميكروكلاو_ستريمس_كلاود_ضبط_سيسيون_يد": "microclaw_streams.claude.set_session_id",
}

MICROCLAW_STREAMS_CONSTS = {
    "ميكروكلاو_ستريمس_كلاود_سيستيم_برومبت": "microclaw_streams.claude.SYSTEM_PROMPT",
}

IMPORT_MODULES = ['microclaw_streams', 'microclaw_streams.claude', 'microclaw_streams.speaker']
IMPORT_CHECK = r"(?<![\w.])(?:microclaw_streams)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MICROCLAW_STREAMS_HELP = [
    "# microclaw_streams - مكتبة microclaw_streams للغة APL",
]

_MICROCLAW_STREAMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _microclaw_streams_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MICROCLAW_STREAMS_CONSTS:
        return MICROCLAW_STREAMS_CONSTS[word]
    if word in MICROCLAW_STREAMS_FUNCS:
        return MICROCLAW_STREAMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MICROCLAW_STREAMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MICROCLAW_STREAMS_TOKEN.sub(_microclaw_streams_replace, text)
