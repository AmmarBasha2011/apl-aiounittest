"""مولّد تلقائياً — مكتبة aiounittest لـ APL.

مكتبة aiounittest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiounittest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOUNITTEST_FUNCS = {
    "ياونيتيست_كاس_اسينك_تيست_كاس": "aiounittest.case.AsyncTestCase",
    "ياونيتيست_كاس_اسينك_تيست_كاس_جلب_يفينت_لوب": "aiounittest.case.AsyncTestCase.get_event_loop",
    "ياونيتيست_موك_اسينك_موك_مكرر": "aiounittest.mock.AsyncMockIterator",
    "ياونيتيست_موك_اسينك_موك_مكرر_اسيرت_تكرار_عدد": "aiounittest.mock.AsyncMockIterator.assertIterCount",
    "ياونيتيست_موك_اسينك_موك_مكرر_اسيرت_فولي_كونسوميد": "aiounittest.mock.AsyncMockIterator.assertFullyConsumed",
    "ياونيتيست_هيلبيرس_شغّل_تزامن": "aiounittest.helpers.run_sync",
    "ياونيتيست_هيلبيرس_فوتوريزيد": "aiounittest.helpers.futurized",
}

AIOUNITTEST_CONSTS = {
}

IMPORT_MODULES = ['aiounittest', 'aiounittest.case', 'aiounittest.helpers', 'aiounittest.mock']
IMPORT_CHECK = r"(?<![\w.])(?:aiounittest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOUNITTEST_HELP = [
    "# aiounittest - مكتبة aiounittest للغة APL",
]

_AIOUNITTEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiounittest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOUNITTEST_CONSTS:
        return AIOUNITTEST_CONSTS[word]
    if word in AIOUNITTEST_FUNCS:
        return AIOUNITTEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOUNITTEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOUNITTEST_TOKEN.sub(_aiounittest_replace, text)
