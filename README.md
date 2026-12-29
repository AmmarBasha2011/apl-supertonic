Last updated: 2026-12-06

# مكتبة supertonic للغة APL

مكتبة supertonic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `supertonic`.

## التثبيت

```
عمار مكتبة تحميل supertonic
```

أو من داخل مشروعك:

```apl
استورد supertonic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `supertonic`، فلازم تكون متسطبة:

```
pip install supertonic
```

## الكلمات اللي بتضيفها

**119 عنصراً عربياً** (الدوال: 77، الثوابت: 42).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوبيرتونيك_إعداد_جلب_موديل_إعداد` | `supertonic.config.get_model_config` | دالة |
| `سوبيرتونيك_إعداد_جلب_موديل_ذاكرة_مؤقتة_دير` | `supertonic.config.get_model_cache_dir` | دالة |
| `سوبيرتونيك_إعداد_جلب_موديل_ريبو` | `supertonic.config.get_model_repo` | دالة |
| `سوبيرتونيك_إعداد_جلب_موديل_ريفيسيون` | `supertonic.config.get_model_revision` | دالة |
| `سوبيرتونيك_إعداد_هل_مولتيلينجوال_موديل` | `supertonic.config.is_multilingual_model` | دالة |
| `سوبيرتونيك_بيبيلين_TTS` | `supertonic.pipeline.TTS` | دالة |
| `سوبيرتونيك_بيبيلين_TTS_جلب_فويك_ستيل` | `supertonic.pipeline.TTS.get_voice_style` | دالة |
| `سوبيرتونيك_بيبيلين_TTS_جلب_فويك_ستيل_فروم_مسار` | `supertonic.pipeline.TTS.get_voice_style_from_path` | دالة |
| `سوبيرتونيك_بيبيلين_TTS_ساف_اوديو` | `supertonic.pipeline.TTS.save_audio` | دالة |
| `سوبيرتونيك_بيبيلين_TTS_سينثيسيز` | `supertonic.pipeline.TTS.synthesize` | دالة |
| `سوبيرتونيك_سيرفير_اب_إنشاء_اب` | `supertonic.server.app.create_app` | دالة |
| `سوبيرتونيك_سيرفير_اب_ستيل_يمبورت_حجم_حد` | `supertonic.server.app.StyleImportSizeLimit` | دالة |
| `سوبيرتونيك_سيرفير_اب_سيرفير_حالة` | `supertonic.server.app.ServerState` | دالة |
| `سوبيرتونيك_سيرفير_اوديو_دوراتيون_ثوانٍ` | `supertonic.server.audio.duration_seconds` | دالة |
| `سوبيرتونيك_سيرفير_اوديو_فورمات_إلى_ميم` | `supertonic.server.audio.format_to_mime` | دالة |
| `سوبيرتونيك_سيرفير_اوديو_كويرك_ريسبونس_فورمات` | `supertonic.server.audio.coerce_response_format` | دالة |
| `سوبيرتونيك_سيرفير_اوديو_ونسوبورتيد_اوديو_فورمات` | `supertonic.server.audio.UnsupportedAudioFormat` | دالة |
| `سوبيرتونيك_سيرفير_اوديو_ينكود_اوديو` | `supertonic.server.audio.encode_audio` | دالة |
| `سوبيرتونيك_سيرفير_راوتيس_ريجيستير_راوتيس` | `supertonic.server.routes.register_routes` | دالة |
| `سوبيرتونيك_سيرفير_راوتيس_ونكنون_فويك` | `supertonic.server.routes.UnknownVoice` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_TTS_ريكويست` | `supertonic.server.schemas.TTSRequest` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_افتح_AI_سبيتش_ريكويست` | `supertonic.server.schemas.OpenAISpeechRequest` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_افتح_AI_سبيتش_ريكويست_فاليد_موديلس` | `supertonic.server.schemas.OpenAISpeechRequest.valid_models` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_باتش_ديفاولتس` | `supertonic.server.schemas.BatchDefaults` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_باتش_ريسبونس` | `supertonic.server.schemas.BatchResponse` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_باتش_ريكويست` | `supertonic.server.schemas.BatchRequest` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_باتش_عنصر` | `supertonic.server.schemas.BatchItem` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_باتش_نتيجة_عنصر` | `supertonic.server.schemas.BatchResultItem` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_خطأ_ديتيل` | `supertonic.server.schemas.ErrorDetail` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_خطأ_ينفيلوب` | `supertonic.server.schemas.ErrorEnvelope` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_ستيل_معلومات` | `supertonic.server.schemas.StyleInfo` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_ستيل_يمبورت_JSON` | `supertonic.server.schemas.StyleImportJSON` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_ستيل_يمبورت_ريسبونس` | `supertonic.server.schemas.StyleImportResponse` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_ستيليس_ريسبونس` | `supertonic.server.schemas.StylesResponse` | دالة |
| `سوبيرتونيك_سيرفير_ستشيماس_هيلث_ريسبونس` | `supertonic.server.schemas.HealthResponse` | دالة |
| `سوبيرتونيك_سيرفير_ستيليس_ستور_افتراضي_كوستوم_ستيليس_دير` | `supertonic.server.styles_store.default_custom_styles_dir` | دالة |
| `سوبيرتونيك_سيرفير_ستيليس_ستور_ساف` | `supertonic.server.styles_store.save` | دالة |
| `سوبيرتونيك_سيرفير_ستيليس_ستور_سانيتيز_اسم` | `supertonic.server.styles_store.sanitize_name` | دالة |
| `سوبيرتونيك_سيرفير_ستيليس_ستور_ستيل_اسم_كونفليكت` | `supertonic.server.styles_store.StyleNameConflict` | دالة |
| `سوبيرتونيك_سيرفير_ستيليس_ستور_سكان` | `supertonic.server.styles_store.scan` | دالة |
| `سوبيرتونيك_سيرفير_ستيليس_ستور_ينفاليد_ستيل_اسم` | `supertonic.server.styles_store.InvalidStyleName` | دالة |
| `سوبيرتونيك_كلي_إنشاء_بارسير` | `supertonic.cli.create_parser` | دالة |
| `سوبيرتونيك_كلي_كمد_تس` | `supertonic.cli.cmd_tts` | دالة |
| `سوبيرتونيك_كلي_كمد_دونلود` | `supertonic.cli.cmd_download` | دالة |
| `سوبيرتونيك_كلي_كمد_سي` | `supertonic.cli.cmd_say` | دالة |
| `سوبيرتونيك_كلي_كمد_سيرف` | `supertonic.cli.cmd_serve` | دالة |
| `سوبيرتونيك_كلي_كمد_فيرسيون` | `supertonic.cli.cmd_version` | دالة |
| `سوبيرتونيك_كلي_كمد_قائمة_فويسيس` | `supertonic.cli.cmd_list_voices` | دالة |
| `سوبيرتونيك_كلي_كمد_معلومات` | `supertonic.cli.cmd_info` | دالة |
| `سوبيرتونيك_كلي_مين` | `supertonic.cli.main` | دالة |
| `سوبيرتونيك_كور_جلب_لاتينت_ماسك` | `supertonic.core.get_latent_mask` | دالة |
| `سوبيرتونيك_كور_ستيل` | `supertonic.core.Style` | دالة |
| `سوبيرتونيك_كور_سوبيرتونيك` | `supertonic.core.Supertonic` | دالة |
| `سوبيرتونيك_كور_سوبيرتونيك_عينة_نويسي_لاتينت` | `supertonic.core.Supertonic.sample_noisy_latent` | دالة |
| `سوبيرتونيك_كور_طول_إلى_ماسك` | `supertonic.core.length_to_mask` | دالة |
| `سوبيرتونيك_كور_ونيكود_بروسيسور` | `supertonic.core.UnicodeProcessor` | دالة |
| `سوبيرتونيك_كور_ونيكود_بروسيسور_فاليدات_نص` | `supertonic.core.UnicodeProcessor.validate_text` | دالة |
| `سوبيرتونيك_كور_ونيكود_بروسيسور_فاليدات_نص_قائمة` | `supertonic.core.UnicodeProcessor.validate_text_list` | دالة |
| `سوبيرتونيك_لودير_جلب_ذاكرة_مؤقتة_دير` | `supertonic.loader.get_cache_dir` | دالة |
| `سوبيرتونيك_لودير_جلب_كل_ونكس_مودول_ريلاتيف_باثس` | `supertonic.loader.get_all_onnx_module_relative_paths` | دالة |
| `سوبيرتونيك_لودير_حمّل_فويك_ستيل_فروم_اسم` | `supertonic.loader.load_voice_style_from_name` | دالة |
| `سوبيرتونيك_لودير_حمّل_فويك_ستيل_فروم_جسون_ملف` | `supertonic.loader.load_voice_style_from_json_file` | دالة |
| `سوبيرتونيك_لودير_حمّل_كونفيجس` | `supertonic.loader.load_configs` | دالة |
| `سوبيرتونيك_لودير_حمّل_موديل` | `supertonic.loader.load_model` | دالة |
| `سوبيرتونيك_لودير_حمّل_نص_بروسيسور` | `supertonic.loader.load_text_processor` | دالة |
| `سوبيرتونيك_لودير_حمّل_ونكس_مودوليس` | `supertonic.loader.load_onnx_modules` | دالة |
| `سوبيرتونيك_لودير_دونلود_موديل` | `supertonic.loader.download_model` | دالة |
| `سوبيرتونيك_لودير_قائمة_افيلابل_فويك_ستيل_باثس` | `supertonic.loader.list_available_voice_style_paths` | دالة |
| `سوبيرتونيك_لودير_قائمة_افيلابل_فويك_ستيل_ناميس` | `supertonic.loader.list_available_voice_style_names` | دالة |
| `سوبيرتونيك_لودير_يملك_كل_ونكس_مودوليس` | `supertonic.loader.has_all_onnx_modules` | دالة |
| `سوبيرتونيك_وتيلس_تيمير` | `supertonic.utils.timer` | دالة |
| `سوبيرتونيك_وتيلس_جلب_اوديو_دوراتيون` | `supertonic.utils.get_audio_duration` | دالة |
| `سوبيرتونيك_وتيلس_سانيتيز_فيلينام` | `supertonic.utils.sanitize_filename` | دالة |
| `سوبيرتونيك_وتيلس_فاليدات_فويك_ستيل_فورمات` | `supertonic.utils.validate_voice_style_format` | دالة |
| `سوبيرتونيك_وتيلس_فورمات_دوراتيون` | `supertonic.utils.format_duration` | دالة |
| `سوبيرتونيك_وتيلس_مقطع_نص` | `supertonic.utils.chunk_text` | دالة |
| `سوبيرتونيك_وتيلس_ينسور_دير` | `supertonic.utils.ensure_dir` | دالة |
| `سوبيرتونيك_إعداد_LOG_LEVEL` | `supertonic.config.LOG_LEVEL` | ثابت |
| `سوبيرتونيك_إعداد_LOG_فورمات` | `supertonic.config.LOG_FORMAT` | ثابت |
| `سوبيرتونيك_إعداد_MAX_SPEED` | `supertonic.config.MAX_SPEED` | ثابت |
| `سوبيرتونيك_إعداد_MAX_TEXT_طول` | `supertonic.config.MAX_TEXT_LENGTH` | ثابت |
| `سوبيرتونيك_إعداد_MAX_TOTAL_STEPS` | `supertonic.config.MAX_TOTAL_STEPS` | ثابت |
| `سوبيرتونيك_إعداد_MIN_SPEED` | `supertonic.config.MIN_SPEED` | ثابت |
| `سوبيرتونيك_إعداد_MIN_TOTAL_STEPS` | `supertonic.config.MIN_TOTAL_STEPS` | ثابت |
| `سوبيرتونيك_إعداد_افتراضي_MAX_CHUNK_طول` | `supertonic.config.DEFAULT_MAX_CHUNK_LENGTH` | ثابت |
| `سوبيرتونيك_إعداد_افتراضي_MAX_CHUNK_طول_KO` | `supertonic.config.DEFAULT_MAX_CHUNK_LENGTH_KO` | ثابت |
| `سوبيرتونيك_إعداد_افتراضي_MODEL` | `supertonic.config.DEFAULT_MODEL` | ثابت |
| `سوبيرتونيك_إعداد_افتراضي_MODEL_REPO` | `supertonic.config.DEFAULT_MODEL_REPO` | ثابت |
| `سوبيرتونيك_إعداد_افتراضي_SPEED` | `supertonic.config.DEFAULT_SPEED` | ثابت |
| `سوبيرتونيك_إعداد_افتراضي_TOTAL_STEPS` | `supertonic.config.DEFAULT_TOTAL_STEPS` | ثابت |
| `سوبيرتونيك_إعداد_افتراضي_سيلينك_دوراتيون` | `supertonic.config.DEFAULT_SILENCE_DURATION` | ثابت |
| `سوبيرتونيك_إعداد_افتراضي_لانجواج` | `supertonic.config.DEFAULT_LANGUAGE` | ثابت |
| `سوبيرتونيك_إعداد_ونكنون_لانجواج` | `supertonic.config.UNKNOWN_LANGUAGE` | ثابت |
| `سوبيرتونيك_افتراضي_MODEL` | `supertonic.DEFAULT_MODEL` | ثابت |
| `سوبيرتونيك_افتراضي_لانجواج` | `supertonic.DEFAULT_LANGUAGE` | ثابت |
| `سوبيرتونيك_بيبيلين_MAX_TEXT_طول` | `supertonic.pipeline.MAX_TEXT_LENGTH` | ثابت |
| `سوبيرتونيك_بيبيلين_MAX_TOTAL_STEPS` | `supertonic.pipeline.MAX_TOTAL_STEPS` | ثابت |
| `سوبيرتونيك_بيبيلين_MIN_TOTAL_STEPS` | `supertonic.pipeline.MIN_TOTAL_STEPS` | ثابت |
| `سوبيرتونيك_بيبيلين_افتراضي_MAX_CHUNK_طول` | `supertonic.pipeline.DEFAULT_MAX_CHUNK_LENGTH` | ثابت |
| `سوبيرتونيك_بيبيلين_افتراضي_MAX_CHUNK_طول_KO` | `supertonic.pipeline.DEFAULT_MAX_CHUNK_LENGTH_KO` | ثابت |
| `سوبيرتونيك_بيبيلين_افتراضي_MODEL` | `supertonic.pipeline.DEFAULT_MODEL` | ثابت |
| `سوبيرتونيك_بيبيلين_افتراضي_SPEED` | `supertonic.pipeline.DEFAULT_SPEED` | ثابت |
| `سوبيرتونيك_بيبيلين_افتراضي_TOTAL_STEPS` | `supertonic.pipeline.DEFAULT_TOTAL_STEPS` | ثابت |
| `سوبيرتونيك_بيبيلين_افتراضي_سيلينك_دوراتيون` | `supertonic.pipeline.DEFAULT_SILENCE_DURATION` | ثابت |
| `سوبيرتونيك_بيبيلين_افتراضي_لانجواج` | `supertonic.pipeline.DEFAULT_LANGUAGE` | ثابت |
| `سوبيرتونيك_بيبيلين_ونكنون_لانجواج` | `supertonic.pipeline.UNKNOWN_LANGUAGE` | ثابت |
| `سوبيرتونيك_سيرفير_اب_MAX_STYLE_يمبورت_BYTES` | `supertonic.server.app.MAX_STYLE_IMPORT_BYTES` | ثابت |
| `سوبيرتونيك_سيرفير_اب_TYPE_تشيكينج` | `supertonic.server.app.TYPE_CHECKING` | ثابت |
| `سوبيرتونيك_سيرفير_اب_افتراضي_MODEL` | `supertonic.server.app.DEFAULT_MODEL` | ثابت |
| `سوبيرتونيك_سيرفير_راوتيس_MAX_STYLE_يمبورت_BYTES` | `supertonic.server.routes.MAX_STYLE_IMPORT_BYTES` | ثابت |
| `سوبيرتونيك_سيرفير_راوتيس_TYPE_تشيكينج` | `supertonic.server.routes.TYPE_CHECKING` | ثابت |
| `سوبيرتونيك_سيرفير_ستشيماس_افتراضي_MODEL` | `supertonic.server.schemas.DEFAULT_MODEL` | ثابت |
| `سوبيرتونيك_سيرفير_ستيليس_ستور_افتراضي_MODEL` | `supertonic.server.styles_store.DEFAULT_MODEL` | ثابت |
| `سوبيرتونيك_كلي_افتراضي_MODEL` | `supertonic.cli.DEFAULT_MODEL` | ثابت |
| `سوبيرتونيك_كور_MAX_SPEED` | `supertonic.core.MAX_SPEED` | ثابت |
| `سوبيرتونيك_كور_MIN_SPEED` | `supertonic.core.MIN_SPEED` | ثابت |
| `سوبيرتونيك_لودير_افتراضي_MODEL` | `supertonic.loader.DEFAULT_MODEL` | ثابت |
| `سوبيرتونيك_لودير_افتراضي_MODEL_REPO` | `supertonic.loader.DEFAULT_MODEL_REPO` | ثابت |
| `سوبيرتونيك_ونكنون_لانجواج` | `supertonic.UNKNOWN_LANGUAGE` | ثابت |
