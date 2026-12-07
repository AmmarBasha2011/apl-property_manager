"""مولّد تلقائياً — مكتبة property_manager لـ APL.

مكتبة property_manager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية property_manager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROPERTY_MANAGER_FUNCS = {
    "بروبيرتي_ماناجير_امسح_بروبيرتي": "property_manager.clear_property",
    "بروبيرتي_ماناجير_بروبيرتي_ماناجير": "property_manager.PropertyManager",
    "بروبيرتي_ماناجير_بروبيرتي_ماناجير_امسح_مخزّن_بروبيرتيس": "property_manager.PropertyManager.clear_cached_properties",
    "بروبيرتي_ماناجير_بروبيرتي_ماناجير_جد_بروبيرتيس": "property_manager.PropertyManager.find_properties",
    "بروبيرتي_ماناجير_بروبيرتي_ماناجير_ريندير_بروبيرتيس": "property_manager.PropertyManager.render_properties",
    "بروبيرتي_ماناجير_بروبيرتي_ماناجير_ضبط_بروبيرتيس": "property_manager.PropertyManager.set_properties",
    "بروبيرتي_ماناجير_بروبيرتي_ماناجير_هاف_بروبيرتي": "property_manager.PropertyManager.have_property",
    "بروبيرتي_ماناجير_ريكويريد_بروبيرتي": "property_manager.required_property",
    "بروبيرتي_ماناجير_سفينكس_ألحق_بروبيرتي_دوكس": "property_manager.sphinx.append_property_docs",
    "بروبيرتي_ماناجير_سفينكس_سيتوب": "property_manager.sphinx.setup",
    "بروبيرتي_ماناجير_سفينكس_نوع_ينسبيكتور": "property_manager.sphinx.TypeInspector",
    "بروبيرتي_ماناجير_سفينكس_نوع_ينسبيكتور_فورمات_بروبيرتيس": "property_manager.sphinx.TypeInspector.format_properties",
    "بروبيرتي_ماناجير_سفينكس_نوع_ينسبيكتور_فورمات_ميثودس": "property_manager.sphinx.TypeInspector.format_methods",
    "بروبيرتي_ماناجير_سفينكس_هل_سويتابل_نوع": "property_manager.sphinx.is_suitable_type",
    "بروبيرتي_ماناجير_ضبط_بروبيرتي": "property_manager.set_property",
    "بروبيرتي_ماناجير_فورمات_بروبيرتي": "property_manager.format_property",
    "بروبيرتي_ماناجير_كسول_بروبيرتي": "property_manager.lazy_property",
    "بروبيرتي_ماناجير_كوستوم_بروبيرتي": "property_manager.custom_property",
    "بروبيرتي_ماناجير_كوستوم_بروبيرتي_كومبوس_وساج_نوتيس": "property_manager.custom_property.compose_usage_notes",
    "بروبيرتي_ماناجير_كوستوم_بروبيرتي_ينجيكت_وساج_نوتيس": "property_manager.custom_property.inject_usage_notes",
    "بروبيرتي_ماناجير_كوستوم_بروبيرتي_ينسور_كالابل": "property_manager.custom_property.ensure_callable",
    "بروبيرتي_ماناجير_مخزّن_بروبيرتي": "property_manager.cached_property",
    "بروبيرتي_ماناجير_مفتاح_بروبيرتي": "property_manager.key_property",
    "بروبيرتي_ماناجير_موتابل_بروبيرتي": "property_manager.mutable_property",
    "بروبيرتي_ماناجير_وريتابل_بروبيرتي": "property_manager.writable_property",
}

PROPERTY_MANAGER_CONSTS = {
    "بروبيرتي_ماناجير_KEY_بروبيرتي_NOTE": "property_manager.KEY_PROPERTY_NOTE",
    "بروبيرتي_ماناجير_USAGE_NOTES_فاريابل": "property_manager.USAGE_NOTES_VARIABLE",
    "بروبيرتي_ماناجير_USAGE_NOTES_ينابليد": "property_manager.USAGE_NOTES_ENABLED",
    "بروبيرتي_ماناجير_ديناميك_بروبيرتي_NOTE": "property_manager.DYNAMIC_PROPERTY_NOTE",
    "بروبيرتي_ماناجير_ريسيتابل_مخزّن_بروبيرتي_NOTE": "property_manager.RESETTABLE_CACHED_PROPERTY_NOTE",
    "بروبيرتي_ماناجير_ريسيتابل_وريتابل_بروبيرتي_NOTE": "property_manager.RESETTABLE_WRITABLE_PROPERTY_NOTE",
    "بروبيرتي_ماناجير_ريكويريد_بروبيرتي_NOTE": "property_manager.REQUIRED_PROPERTY_NOTE",
    "بروبيرتي_ماناجير_سفينكس_اكتيف": "property_manager.SPHINX_ACTIVE",
    "بروبيرتي_ماناجير_كوستوم_بروبيرتي_NOTE": "property_manager.CUSTOM_PROPERTY_NOTE",
    "بروبيرتي_ماناجير_مخزّن_بروبيرتي_NOTE": "property_manager.CACHED_PROPERTY_NOTE",
    "بروبيرتي_ماناجير_وريتابل_بروبيرتي_NOTE": "property_manager.WRITABLE_PROPERTY_NOTE",
    "بروبيرتي_ماناجير_ينفيرونمينت_بروبيرتي_NOTE": "property_manager.ENVIRONMENT_PROPERTY_NOTE",
}

IMPORT_MODULES = ['property_manager', 'property_manager.sphinx']
IMPORT_CHECK = r"(?<![\w.])(?:property_manager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROPERTY_MANAGER_HELP = [
    "# property_manager - مكتبة property_manager للغة APL",
]

_PROPERTY_MANAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _property_manager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROPERTY_MANAGER_CONSTS:
        return PROPERTY_MANAGER_CONSTS[word]
    if word in PROPERTY_MANAGER_FUNCS:
        return PROPERTY_MANAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROPERTY_MANAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROPERTY_MANAGER_TOKEN.sub(_property_manager_replace, text)
