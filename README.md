Last updated: 2026-12-07

# مكتبة property_manager للغة APL

مكتبة property_manager للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `property_manager`.

## التثبيت

```
عمار مكتبة تحميل property_manager
```

أو من داخل مشروعك:

```apl
استورد property_manager
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `property_manager`، فلازم تكون متسطبة:

```
pip install property-manager
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 25، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بروبيرتي_ماناجير_امسح_بروبيرتي` | `property_manager.clear_property` | دالة |
| `بروبيرتي_ماناجير_بروبيرتي_ماناجير` | `property_manager.PropertyManager` | دالة |
| `بروبيرتي_ماناجير_بروبيرتي_ماناجير_امسح_مخزّن_بروبيرتيس` | `property_manager.PropertyManager.clear_cached_properties` | دالة |
| `بروبيرتي_ماناجير_بروبيرتي_ماناجير_جد_بروبيرتيس` | `property_manager.PropertyManager.find_properties` | دالة |
| `بروبيرتي_ماناجير_بروبيرتي_ماناجير_ريندير_بروبيرتيس` | `property_manager.PropertyManager.render_properties` | دالة |
| `بروبيرتي_ماناجير_بروبيرتي_ماناجير_ضبط_بروبيرتيس` | `property_manager.PropertyManager.set_properties` | دالة |
| `بروبيرتي_ماناجير_بروبيرتي_ماناجير_هاف_بروبيرتي` | `property_manager.PropertyManager.have_property` | دالة |
| `بروبيرتي_ماناجير_ريكويريد_بروبيرتي` | `property_manager.required_property` | دالة |
| `بروبيرتي_ماناجير_سفينكس_ألحق_بروبيرتي_دوكس` | `property_manager.sphinx.append_property_docs` | دالة |
| `بروبيرتي_ماناجير_سفينكس_سيتوب` | `property_manager.sphinx.setup` | دالة |
| `بروبيرتي_ماناجير_سفينكس_نوع_ينسبيكتور` | `property_manager.sphinx.TypeInspector` | دالة |
| `بروبيرتي_ماناجير_سفينكس_نوع_ينسبيكتور_فورمات_بروبيرتيس` | `property_manager.sphinx.TypeInspector.format_properties` | دالة |
| `بروبيرتي_ماناجير_سفينكس_نوع_ينسبيكتور_فورمات_ميثودس` | `property_manager.sphinx.TypeInspector.format_methods` | دالة |
| `بروبيرتي_ماناجير_سفينكس_هل_سويتابل_نوع` | `property_manager.sphinx.is_suitable_type` | دالة |
| `بروبيرتي_ماناجير_ضبط_بروبيرتي` | `property_manager.set_property` | دالة |
| `بروبيرتي_ماناجير_فورمات_بروبيرتي` | `property_manager.format_property` | دالة |
| `بروبيرتي_ماناجير_كسول_بروبيرتي` | `property_manager.lazy_property` | دالة |
| `بروبيرتي_ماناجير_كوستوم_بروبيرتي` | `property_manager.custom_property` | دالة |
| `بروبيرتي_ماناجير_كوستوم_بروبيرتي_كومبوس_وساج_نوتيس` | `property_manager.custom_property.compose_usage_notes` | دالة |
| `بروبيرتي_ماناجير_كوستوم_بروبيرتي_ينجيكت_وساج_نوتيس` | `property_manager.custom_property.inject_usage_notes` | دالة |
| `بروبيرتي_ماناجير_كوستوم_بروبيرتي_ينسور_كالابل` | `property_manager.custom_property.ensure_callable` | دالة |
| `بروبيرتي_ماناجير_مخزّن_بروبيرتي` | `property_manager.cached_property` | دالة |
| `بروبيرتي_ماناجير_مفتاح_بروبيرتي` | `property_manager.key_property` | دالة |
| `بروبيرتي_ماناجير_موتابل_بروبيرتي` | `property_manager.mutable_property` | دالة |
| `بروبيرتي_ماناجير_وريتابل_بروبيرتي` | `property_manager.writable_property` | دالة |
| `بروبيرتي_ماناجير_KEY_بروبيرتي_NOTE` | `property_manager.KEY_PROPERTY_NOTE` | ثابت |
| `بروبيرتي_ماناجير_USAGE_NOTES_فاريابل` | `property_manager.USAGE_NOTES_VARIABLE` | ثابت |
| `بروبيرتي_ماناجير_USAGE_NOTES_ينابليد` | `property_manager.USAGE_NOTES_ENABLED` | ثابت |
| `بروبيرتي_ماناجير_ديناميك_بروبيرتي_NOTE` | `property_manager.DYNAMIC_PROPERTY_NOTE` | ثابت |
| `بروبيرتي_ماناجير_ريسيتابل_مخزّن_بروبيرتي_NOTE` | `property_manager.RESETTABLE_CACHED_PROPERTY_NOTE` | ثابت |
| `بروبيرتي_ماناجير_ريسيتابل_وريتابل_بروبيرتي_NOTE` | `property_manager.RESETTABLE_WRITABLE_PROPERTY_NOTE` | ثابت |
| `بروبيرتي_ماناجير_ريكويريد_بروبيرتي_NOTE` | `property_manager.REQUIRED_PROPERTY_NOTE` | ثابت |
| `بروبيرتي_ماناجير_سفينكس_اكتيف` | `property_manager.SPHINX_ACTIVE` | ثابت |
| `بروبيرتي_ماناجير_كوستوم_بروبيرتي_NOTE` | `property_manager.CUSTOM_PROPERTY_NOTE` | ثابت |
| `بروبيرتي_ماناجير_مخزّن_بروبيرتي_NOTE` | `property_manager.CACHED_PROPERTY_NOTE` | ثابت |
| `بروبيرتي_ماناجير_وريتابل_بروبيرتي_NOTE` | `property_manager.WRITABLE_PROPERTY_NOTE` | ثابت |
| `بروبيرتي_ماناجير_ينفيرونمينت_بروبيرتي_NOTE` | `property_manager.ENVIRONMENT_PROPERTY_NOTE` | ثابت |
