"""مولّد تلقائياً — مكتبة tdigest لـ APL.

مكتبة tdigest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tdigest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TDIGEST_FUNCS = {
    "تديجيست_تديجيست_T_ديجيست": "tdigest.tdigest.TDigest",
    "تديجيست_تديجيست_T_ديجيست_إلى_قاموس": "tdigest.tdigest.TDigest.to_dict",
    "تديجيست_تديجيست_T_ديجيست_باتش_حدّث": "tdigest.tdigest.TDigest.batch_update",
    "تديجيست_تديجيست_T_ديجيست_بيرسينتيل": "tdigest.tdigest.TDigest.percentile",
    "تديجيست_تديجيست_T_ديجيست_تريميد_متوسط": "tdigest.tdigest.TDigest.trimmed_mean",
    "تديجيست_تديجيست_T_ديجيست_حدّث": "tdigest.tdigest.TDigest.update",
    "تديجيست_تديجيست_T_ديجيست_حدّث_سينترويدس_فروم_قائمة": "tdigest.tdigest.TDigest.update_centroids_from_list",
    "تديجيست_تديجيست_T_ديجيست_حدّث_فروم_قاموس": "tdigest.tdigest.TDigest.update_from_dict",
    "تديجيست_تديجيست_T_ديجيست_سينترويدس_إلى_قائمة": "tdigest.tdigest.TDigest.centroids_to_list",
    "تديجيست_تديجيست_T_ديجيست_كدف": "tdigest.tdigest.TDigest.cdf",
    "تديجيست_تديجيست_T_ديجيست_كومبريس": "tdigest.tdigest.TDigest.compress",
    "تديجيست_تديجيست_سينترويد": "tdigest.tdigest.Centroid",
    "تديجيست_تديجيست_سينترويد_حدّث": "tdigest.tdigest.Centroid.update",
}

TDIGEST_CONSTS = {
}

IMPORT_MODULES = ['tdigest', 'tdigest.tdigest']
IMPORT_CHECK = r"(?<![\w.])(?:tdigest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TDIGEST_HELP = [
    "# tdigest - مكتبة tdigest للغة APL",
]

_TDIGEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tdigest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TDIGEST_CONSTS:
        return TDIGEST_CONSTS[word]
    if word in TDIGEST_FUNCS:
        return TDIGEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TDIGEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TDIGEST_TOKEN.sub(_tdigest_replace, text)
