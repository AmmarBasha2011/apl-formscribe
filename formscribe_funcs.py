"""مولّد تلقائياً — مكتبة formscribe لـ APL.

مكتبة formscribe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية formscribe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FORMSCRIBE_FUNCS = {
    "مكتبة_خطأ_سوبميت_خطأ": "formscribe.error.SubmitError",
    "مكتبة_خطأ_فاليداتيون_خطأ": "formscribe.error.ValidationError",
    "مكتبة_خطأ_ينفاليد_فيلد_خطأ": "formscribe.error.InvalidFieldError",
    "مكتبة_فورم": "formscribe.Form",
    "مكتبة_فورم_بويلد_كوارجس": "formscribe.Form.build_kwargs",
    "مكتبة_فورم_جلب_فيلد_ديبيندينسيس": "formscribe.Form.get_field_dependencies",
    "مكتبة_فورم_جلب_فيلدس": "formscribe.Form.get_fields",
    "مكتبة_فورم_سوبميت": "formscribe.Form.submit",
    "مكتبة_فورم_فاليدات": "formscribe.Form.validate",
    "مكتبة_فورم_فاليدات_فيلد": "formscribe.Form.validate_field",
    "مكتبة_فيلد": "formscribe.Field",
    "مكتبة_فيلد_سوبميت": "formscribe.Field.submit",
    "مكتبة_فيلد_فاليدات": "formscribe.Field.validate",
    "مكتبة_ميتا_فيلد_ميتا": "formscribe.meta.FieldMeta",
    "مكتبة_وتيل_جلب_اتريبوتيس": "formscribe.util.get_attributes",
}

FORMSCRIBE_CONSTS = {
}

IMPORT_MODULES = ['formscribe', 'formscribe.error', 'formscribe.meta', 'formscribe.util']
IMPORT_CHECK = r"(?<![\w.])(?:formscribe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FORMSCRIBE_HELP = [
    "# formscribe - مكتبة formscribe للغة APL",
]

_FORMSCRIBE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _formscribe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FORMSCRIBE_CONSTS:
        return FORMSCRIBE_CONSTS[word]
    if word in FORMSCRIBE_FUNCS:
        return FORMSCRIBE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FORMSCRIBE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FORMSCRIBE_TOKEN.sub(_formscribe_replace, text)
