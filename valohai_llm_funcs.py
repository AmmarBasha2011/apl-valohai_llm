"""مولّد تلقائياً — مكتبة valohai_llm لـ APL.

مكتبة valohai_llm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية valohai_llm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VALOHAI_LLM_FUNCS = {
    "فالوهي_لم_بارسيرس_افتراضي_عناصر_فروم": "valohai_llm.parsers.default_items_from",
    "فالوهي_لم_بارسيرس_داتاسيت_بارس_خطأ": "valohai_llm.parsers.DatasetParseError",
    "فالوهي_لم_بوست_بوست_نتيجة": "valohai_llm.post.post_result",
    "فالوهي_لم_تاسك_تاسك": "valohai_llm.task.Task",
    "فالوهي_لم_تاسك_تاسك_تكرار_بارامس": "valohai_llm.task.Task.iter_params",
    "فالوهي_لم_تاسك_تاسك_دونلود_داتاسيتس": "valohai_llm.task.Task.download_datasets",
    "فالوهي_لم_تاسك_تاسك_شغّل": "valohai_llm.task.Task.run",
    "فالوهي_لم_تاسك_تاسك_كلينوب": "valohai_llm.task.Task.cleanup",
    "فالوهي_لم_تاسك_جلب_كورينت_تاسك": "valohai_llm.task.get_current_task",
    "فالوهي_لم_تاسك_داتاسيت_معلومات": "valohai_llm.task.DatasetInfo",
}

VALOHAI_LLM_CONSTS = {
    "فالوهي_لم_تاسك_TYPE_تشيكينج": "valohai_llm.task.TYPE_CHECKING",
}

IMPORT_MODULES = ['valohai_llm', 'valohai_llm.parsers', 'valohai_llm.post', 'valohai_llm.task']
IMPORT_CHECK = r"(?<![\w.])(?:valohai_llm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VALOHAI_LLM_HELP = [
    "# valohai_llm - مكتبة valohai_llm للغة APL",
]

_VALOHAI_LLM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _valohai_llm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VALOHAI_LLM_CONSTS:
        return VALOHAI_LLM_CONSTS[word]
    if word in VALOHAI_LLM_FUNCS:
        return VALOHAI_LLM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VALOHAI_LLM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VALOHAI_LLM_TOKEN.sub(_valohai_llm_replace, text)
