"""مولّد تلقائياً — مكتبة django_choices_field لـ APL.

مكتبة django_choices_field للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_choices_field، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_CHOICES_FIELD_FUNCS = {
    "دجانجو_تشويسيس_فيلد_أنواع_ينتيجير_تشويسيس_علم": "django_choices_field.types.IntegerChoicesFlag",
    "دجانجو_تشويسيس_فيلد_فيلدس_نص_تشويسيس_فيلد": "django_choices_field.fields.TextChoicesField",
    "دجانجو_تشويسيس_فيلد_فيلدس_نص_تشويسيس_فيلد_إلى_بيثون": "django_choices_field.fields.TextChoicesField.to_python",
    "دجانجو_تشويسيس_فيلد_فيلدس_نص_تشويسيس_فيلد_جلب_بريب_قيمة": "django_choices_field.fields.TextChoicesField.get_prep_value",
    "دجانجو_تشويسيس_فيلد_فيلدس_نص_تشويسيس_فيلد_فروم_دب_قيمة": "django_choices_field.fields.TextChoicesField.from_db_value",
    "دجانجو_تشويسيس_فيلد_فيلدس_ينتيجير_تشويسيس_علم_فيلد": "django_choices_field.fields.IntegerChoicesFlagField",
    "دجانجو_تشويسيس_فيلد_فيلدس_ينتيجير_تشويسيس_علم_فيلد_إلى_بيثون": "django_choices_field.fields.IntegerChoicesFlagField.to_python",
    "دجانجو_تشويسيس_فيلد_فيلدس_ينتيجير_تشويسيس_علم_فيلد_جلب_بريب_قيمة": "django_choices_field.fields.IntegerChoicesFlagField.get_prep_value",
    "دجانجو_تشويسيس_فيلد_فيلدس_ينتيجير_تشويسيس_علم_فيلد_فروم_دب_قيمة": "django_choices_field.fields.IntegerChoicesFlagField.from_db_value",
    "دجانجو_تشويسيس_فيلد_فيلدس_ينتيجير_تشويسيس_علم_فيلد_فورمفيلد": "django_choices_field.fields.IntegerChoicesFlagField.formfield",
    "دجانجو_تشويسيس_فيلد_فيلدس_ينتيجير_تشويسيس_فيلد": "django_choices_field.fields.IntegerChoicesField",
    "دجانجو_تشويسيس_فيلد_فيلدس_ينتيجير_تشويسيس_فيلد_إلى_بيثون": "django_choices_field.fields.IntegerChoicesField.to_python",
    "دجانجو_تشويسيس_فيلد_فيلدس_ينتيجير_تشويسيس_فيلد_جلب_بريب_قيمة": "django_choices_field.fields.IntegerChoicesField.get_prep_value",
    "دجانجو_تشويسيس_فيلد_فيلدس_ينتيجير_تشويسيس_فيلد_فروم_دب_قيمة": "django_choices_field.fields.IntegerChoicesField.from_db_value",
    "دجانجو_تشويسيس_فيلد_فيلدس_ينتيجير_تشويسيس_فيلد_فورمفيلد": "django_choices_field.fields.IntegerChoicesField.formfield",
}

DJANGO_CHOICES_FIELD_CONSTS = {
    "دجانجو_تشويسيس_فيلد_أنواع_TYPE_تشيكينج": "django_choices_field.types.TYPE_CHECKING",
}

IMPORT_MODULES = ['django_choices_field', 'django_choices_field.fields', 'django_choices_field.types']
IMPORT_CHECK = r"(?<![\w.])(?:django_choices_field)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_CHOICES_FIELD_HELP = [
    "# django_choices_field - مكتبة django_choices_field للغة APL",
]

_DJANGO_CHOICES_FIELD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_choices_field_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_CHOICES_FIELD_CONSTS:
        return DJANGO_CHOICES_FIELD_CONSTS[word]
    if word in DJANGO_CHOICES_FIELD_FUNCS:
        return DJANGO_CHOICES_FIELD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_CHOICES_FIELD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_CHOICES_FIELD_TOKEN.sub(_django_choices_field_replace, text)
