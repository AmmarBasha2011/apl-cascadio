"""مولّد تلقائياً — مكتبة cascadio لـ APL.

مكتبة cascadio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cascadio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASCADIO_FUNCS = {
    "كاسكاديو_بريميتيفيس_بارس_بريب_فاسيس": "cascadio.primitives.parse_brep_faces",
    "كاسكاديو_بريميتيفيس_بارس_بريميتيف": "cascadio.primitives.parse_primitive",
    "كاسكاديو_بريميتيفيس_بلان": "cascadio.primitives.Plane",
    "كاسكاديو_بريميتيفيس_توروس": "cascadio.primitives.Torus",
    "كاسكاديو_بريميتيفيس_سفير": "cascadio.primitives.Sphere",
    "كاسكاديو_بريميتيفيس_سيليندير": "cascadio.primitives.Cylinder",
    "كاسكاديو_بريميتيفيس_كون": "cascadio.primitives.Cone",
    "كاسكاديو_حمّل": "cascadio.load",
    "كاسكاديو_يكستينسيون_ابلي_بريب_إلى_ميش": "cascadio.extension.apply_brep_to_mesh",
    "كاسكاديو_يكستينسيون_بروسيس_بريب_فاسيس": "cascadio.extension.process_brep_faces",
    "كاسكاديو_يكستينسيون_ريجيستير_هاندلير": "cascadio.extension.register_handler",
}

CASCADIO_CONSTS = {
}

IMPORT_MODULES = ['cascadio', 'cascadio.extension', 'cascadio.primitives']
IMPORT_CHECK = r"(?<![\w.])(?:cascadio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASCADIO_HELP = [
    "# cascadio - مكتبة cascadio للغة APL",
]

_CASCADIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cascadio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASCADIO_CONSTS:
        return CASCADIO_CONSTS[word]
    if word in CASCADIO_FUNCS:
        return CASCADIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASCADIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASCADIO_TOKEN.sub(_cascadio_replace, text)
