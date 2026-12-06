"""مولّد تلقائياً — مكتبة supertonic لـ APL.

مكتبة supertonic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية supertonic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUPERTONIC_FUNCS = {
    "سوبيرتونيك_إعداد_جلب_موديل_إعداد": "supertonic.config.get_model_config",
    "سوبيرتونيك_إعداد_جلب_موديل_ذاكرة_مؤقتة_دير": "supertonic.config.get_model_cache_dir",
    "سوبيرتونيك_إعداد_جلب_موديل_ريبو": "supertonic.config.get_model_repo",
    "سوبيرتونيك_إعداد_جلب_موديل_ريفيسيون": "supertonic.config.get_model_revision",
    "سوبيرتونيك_إعداد_هل_مولتيلينجوال_موديل": "supertonic.config.is_multilingual_model",
    "سوبيرتونيك_بيبيلين_TTS": "supertonic.pipeline.TTS",
    "سوبيرتونيك_بيبيلين_TTS_جلب_فويك_ستيل": "supertonic.pipeline.TTS.get_voice_style",
    "سوبيرتونيك_بيبيلين_TTS_جلب_فويك_ستيل_فروم_مسار": "supertonic.pipeline.TTS.get_voice_style_from_path",
    "سوبيرتونيك_بيبيلين_TTS_ساف_اوديو": "supertonic.pipeline.TTS.save_audio",
    "سوبيرتونيك_بيبيلين_TTS_سينثيسيز": "supertonic.pipeline.TTS.synthesize",
    "سوبيرتونيك_سيرفير_اب_إنشاء_اب": "supertonic.server.app.create_app",
    "سوبيرتونيك_سيرفير_اب_ستيل_يمبورت_حجم_حد": "supertonic.server.app.StyleImportSizeLimit",
    "سوبيرتونيك_سيرفير_اب_سيرفير_حالة": "supertonic.server.app.ServerState",
    "سوبيرتونيك_سيرفير_اوديو_دوراتيون_ثوانٍ": "supertonic.server.audio.duration_seconds",
    "سوبيرتونيك_سيرفير_اوديو_فورمات_إلى_ميم": "supertonic.server.audio.format_to_mime",
    "سوبيرتونيك_سيرفير_اوديو_كويرك_ريسبونس_فورمات": "supertonic.server.audio.coerce_response_format",
    "سوبيرتونيك_سيرفير_اوديو_ونسوبورتيد_اوديو_فورمات": "supertonic.server.audio.UnsupportedAudioFormat",
    "سوبيرتونيك_سيرفير_اوديو_ينكود_اوديو": "supertonic.server.audio.encode_audio",
    "سوبيرتونيك_سيرفير_راوتيس_ريجيستير_راوتيس": "supertonic.server.routes.register_routes",
    "سوبيرتونيك_سيرفير_راوتيس_ونكنون_فويك": "supertonic.server.routes.UnknownVoice",
    "سوبيرتونيك_سيرفير_ستشيماس_TTS_ريكويست": "supertonic.server.schemas.TTSRequest",
    "سوبيرتونيك_سيرفير_ستشيماس_افتح_AI_سبيتش_ريكويست": "supertonic.server.schemas.OpenAISpeechRequest",
    "سوبيرتونيك_سيرفير_ستشيماس_افتح_AI_سبيتش_ريكويست_فاليد_موديلس": "supertonic.server.schemas.OpenAISpeechRequest.valid_models",
    "سوبيرتونيك_سيرفير_ستشيماس_باتش_ديفاولتس": "supertonic.server.schemas.BatchDefaults",
    "سوبيرتونيك_سيرفير_ستشيماس_باتش_ريسبونس": "supertonic.server.schemas.BatchResponse",
    "سوبيرتونيك_سيرفير_ستشيماس_باتش_ريكويست": "supertonic.server.schemas.BatchRequest",
    "سوبيرتونيك_سيرفير_ستشيماس_باتش_عنصر": "supertonic.server.schemas.BatchItem",
    "سوبيرتونيك_سيرفير_ستشيماس_باتش_نتيجة_عنصر": "supertonic.server.schemas.BatchResultItem",
    "سوبيرتونيك_سيرفير_ستشيماس_خطأ_ديتيل": "supertonic.server.schemas.ErrorDetail",
    "سوبيرتونيك_سيرفير_ستشيماس_خطأ_ينفيلوب": "supertonic.server.schemas.ErrorEnvelope",
    "سوبيرتونيك_سيرفير_ستشيماس_ستيل_معلومات": "supertonic.server.schemas.StyleInfo",
    "سوبيرتونيك_سيرفير_ستشيماس_ستيل_يمبورت_JSON": "supertonic.server.schemas.StyleImportJSON",
    "سوبيرتونيك_سيرفير_ستشيماس_ستيل_يمبورت_ريسبونس": "supertonic.server.schemas.StyleImportResponse",
    "سوبيرتونيك_سيرفير_ستشيماس_ستيليس_ريسبونس": "supertonic.server.schemas.StylesResponse",
    "سوبيرتونيك_سيرفير_ستشيماس_هيلث_ريسبونس": "supertonic.server.schemas.HealthResponse",
    "سوبيرتونيك_سيرفير_ستيليس_ستور_افتراضي_كوستوم_ستيليس_دير": "supertonic.server.styles_store.default_custom_styles_dir",
    "سوبيرتونيك_سيرفير_ستيليس_ستور_ساف": "supertonic.server.styles_store.save",
    "سوبيرتونيك_سيرفير_ستيليس_ستور_سانيتيز_اسم": "supertonic.server.styles_store.sanitize_name",
    "سوبيرتونيك_سيرفير_ستيليس_ستور_ستيل_اسم_كونفليكت": "supertonic.server.styles_store.StyleNameConflict",
    "سوبيرتونيك_سيرفير_ستيليس_ستور_سكان": "supertonic.server.styles_store.scan",
    "سوبيرتونيك_سيرفير_ستيليس_ستور_ينفاليد_ستيل_اسم": "supertonic.server.styles_store.InvalidStyleName",
    "سوبيرتونيك_كلي_إنشاء_بارسير": "supertonic.cli.create_parser",
    "سوبيرتونيك_كلي_كمد_تس": "supertonic.cli.cmd_tts",
    "سوبيرتونيك_كلي_كمد_دونلود": "supertonic.cli.cmd_download",
    "سوبيرتونيك_كلي_كمد_سي": "supertonic.cli.cmd_say",
    "سوبيرتونيك_كلي_كمد_سيرف": "supertonic.cli.cmd_serve",
    "سوبيرتونيك_كلي_كمد_فيرسيون": "supertonic.cli.cmd_version",
    "سوبيرتونيك_كلي_كمد_قائمة_فويسيس": "supertonic.cli.cmd_list_voices",
    "سوبيرتونيك_كلي_كمد_معلومات": "supertonic.cli.cmd_info",
    "سوبيرتونيك_كلي_مين": "supertonic.cli.main",
    "سوبيرتونيك_كور_جلب_لاتينت_ماسك": "supertonic.core.get_latent_mask",
    "سوبيرتونيك_كور_ستيل": "supertonic.core.Style",
    "سوبيرتونيك_كور_سوبيرتونيك": "supertonic.core.Supertonic",
    "سوبيرتونيك_كور_سوبيرتونيك_عينة_نويسي_لاتينت": "supertonic.core.Supertonic.sample_noisy_latent",
    "سوبيرتونيك_كور_طول_إلى_ماسك": "supertonic.core.length_to_mask",
    "سوبيرتونيك_كور_ونيكود_بروسيسور": "supertonic.core.UnicodeProcessor",
    "سوبيرتونيك_كور_ونيكود_بروسيسور_فاليدات_نص": "supertonic.core.UnicodeProcessor.validate_text",
    "سوبيرتونيك_كور_ونيكود_بروسيسور_فاليدات_نص_قائمة": "supertonic.core.UnicodeProcessor.validate_text_list",
    "سوبيرتونيك_لودير_جلب_ذاكرة_مؤقتة_دير": "supertonic.loader.get_cache_dir",
    "سوبيرتونيك_لودير_جلب_كل_ونكس_مودول_ريلاتيف_باثس": "supertonic.loader.get_all_onnx_module_relative_paths",
    "سوبيرتونيك_لودير_حمّل_فويك_ستيل_فروم_اسم": "supertonic.loader.load_voice_style_from_name",
    "سوبيرتونيك_لودير_حمّل_فويك_ستيل_فروم_جسون_ملف": "supertonic.loader.load_voice_style_from_json_file",
    "سوبيرتونيك_لودير_حمّل_كونفيجس": "supertonic.loader.load_configs",
    "سوبيرتونيك_لودير_حمّل_موديل": "supertonic.loader.load_model",
    "سوبيرتونيك_لودير_حمّل_نص_بروسيسور": "supertonic.loader.load_text_processor",
    "سوبيرتونيك_لودير_حمّل_ونكس_مودوليس": "supertonic.loader.load_onnx_modules",
    "سوبيرتونيك_لودير_دونلود_موديل": "supertonic.loader.download_model",
    "سوبيرتونيك_لودير_قائمة_افيلابل_فويك_ستيل_باثس": "supertonic.loader.list_available_voice_style_paths",
    "سوبيرتونيك_لودير_قائمة_افيلابل_فويك_ستيل_ناميس": "supertonic.loader.list_available_voice_style_names",
    "سوبيرتونيك_لودير_يملك_كل_ونكس_مودوليس": "supertonic.loader.has_all_onnx_modules",
    "سوبيرتونيك_وتيلس_تيمير": "supertonic.utils.timer",
    "سوبيرتونيك_وتيلس_جلب_اوديو_دوراتيون": "supertonic.utils.get_audio_duration",
    "سوبيرتونيك_وتيلس_سانيتيز_فيلينام": "supertonic.utils.sanitize_filename",
    "سوبيرتونيك_وتيلس_فاليدات_فويك_ستيل_فورمات": "supertonic.utils.validate_voice_style_format",
    "سوبيرتونيك_وتيلس_فورمات_دوراتيون": "supertonic.utils.format_duration",
    "سوبيرتونيك_وتيلس_مقطع_نص": "supertonic.utils.chunk_text",
    "سوبيرتونيك_وتيلس_ينسور_دير": "supertonic.utils.ensure_dir",
}

SUPERTONIC_CONSTS = {
    "سوبيرتونيك_إعداد_LOG_LEVEL": "supertonic.config.LOG_LEVEL",
    "سوبيرتونيك_إعداد_LOG_فورمات": "supertonic.config.LOG_FORMAT",
    "سوبيرتونيك_إعداد_MAX_SPEED": "supertonic.config.MAX_SPEED",
    "سوبيرتونيك_إعداد_MAX_TEXT_طول": "supertonic.config.MAX_TEXT_LENGTH",
    "سوبيرتونيك_إعداد_MAX_TOTAL_STEPS": "supertonic.config.MAX_TOTAL_STEPS",
    "سوبيرتونيك_إعداد_MIN_SPEED": "supertonic.config.MIN_SPEED",
    "سوبيرتونيك_إعداد_MIN_TOTAL_STEPS": "supertonic.config.MIN_TOTAL_STEPS",
    "سوبيرتونيك_إعداد_افتراضي_MAX_CHUNK_طول": "supertonic.config.DEFAULT_MAX_CHUNK_LENGTH",
    "سوبيرتونيك_إعداد_افتراضي_MAX_CHUNK_طول_KO": "supertonic.config.DEFAULT_MAX_CHUNK_LENGTH_KO",
    "سوبيرتونيك_إعداد_افتراضي_MODEL": "supertonic.config.DEFAULT_MODEL",
    "سوبيرتونيك_إعداد_افتراضي_MODEL_REPO": "supertonic.config.DEFAULT_MODEL_REPO",
    "سوبيرتونيك_إعداد_افتراضي_SPEED": "supertonic.config.DEFAULT_SPEED",
    "سوبيرتونيك_إعداد_افتراضي_TOTAL_STEPS": "supertonic.config.DEFAULT_TOTAL_STEPS",
    "سوبيرتونيك_إعداد_افتراضي_سيلينك_دوراتيون": "supertonic.config.DEFAULT_SILENCE_DURATION",
    "سوبيرتونيك_إعداد_افتراضي_لانجواج": "supertonic.config.DEFAULT_LANGUAGE",
    "سوبيرتونيك_إعداد_ونكنون_لانجواج": "supertonic.config.UNKNOWN_LANGUAGE",
    "سوبيرتونيك_افتراضي_MODEL": "supertonic.DEFAULT_MODEL",
    "سوبيرتونيك_افتراضي_لانجواج": "supertonic.DEFAULT_LANGUAGE",
    "سوبيرتونيك_بيبيلين_MAX_TEXT_طول": "supertonic.pipeline.MAX_TEXT_LENGTH",
    "سوبيرتونيك_بيبيلين_MAX_TOTAL_STEPS": "supertonic.pipeline.MAX_TOTAL_STEPS",
    "سوبيرتونيك_بيبيلين_MIN_TOTAL_STEPS": "supertonic.pipeline.MIN_TOTAL_STEPS",
    "سوبيرتونيك_بيبيلين_افتراضي_MAX_CHUNK_طول": "supertonic.pipeline.DEFAULT_MAX_CHUNK_LENGTH",
    "سوبيرتونيك_بيبيلين_افتراضي_MAX_CHUNK_طول_KO": "supertonic.pipeline.DEFAULT_MAX_CHUNK_LENGTH_KO",
    "سوبيرتونيك_بيبيلين_افتراضي_MODEL": "supertonic.pipeline.DEFAULT_MODEL",
    "سوبيرتونيك_بيبيلين_افتراضي_SPEED": "supertonic.pipeline.DEFAULT_SPEED",
    "سوبيرتونيك_بيبيلين_افتراضي_TOTAL_STEPS": "supertonic.pipeline.DEFAULT_TOTAL_STEPS",
    "سوبيرتونيك_بيبيلين_افتراضي_سيلينك_دوراتيون": "supertonic.pipeline.DEFAULT_SILENCE_DURATION",
    "سوبيرتونيك_بيبيلين_افتراضي_لانجواج": "supertonic.pipeline.DEFAULT_LANGUAGE",
    "سوبيرتونيك_بيبيلين_ونكنون_لانجواج": "supertonic.pipeline.UNKNOWN_LANGUAGE",
    "سوبيرتونيك_سيرفير_اب_MAX_STYLE_يمبورت_BYTES": "supertonic.server.app.MAX_STYLE_IMPORT_BYTES",
    "سوبيرتونيك_سيرفير_اب_TYPE_تشيكينج": "supertonic.server.app.TYPE_CHECKING",
    "سوبيرتونيك_سيرفير_اب_افتراضي_MODEL": "supertonic.server.app.DEFAULT_MODEL",
    "سوبيرتونيك_سيرفير_راوتيس_MAX_STYLE_يمبورت_BYTES": "supertonic.server.routes.MAX_STYLE_IMPORT_BYTES",
    "سوبيرتونيك_سيرفير_راوتيس_TYPE_تشيكينج": "supertonic.server.routes.TYPE_CHECKING",
    "سوبيرتونيك_سيرفير_ستشيماس_افتراضي_MODEL": "supertonic.server.schemas.DEFAULT_MODEL",
    "سوبيرتونيك_سيرفير_ستيليس_ستور_افتراضي_MODEL": "supertonic.server.styles_store.DEFAULT_MODEL",
    "سوبيرتونيك_كلي_افتراضي_MODEL": "supertonic.cli.DEFAULT_MODEL",
    "سوبيرتونيك_كور_MAX_SPEED": "supertonic.core.MAX_SPEED",
    "سوبيرتونيك_كور_MIN_SPEED": "supertonic.core.MIN_SPEED",
    "سوبيرتونيك_لودير_افتراضي_MODEL": "supertonic.loader.DEFAULT_MODEL",
    "سوبيرتونيك_لودير_افتراضي_MODEL_REPO": "supertonic.loader.DEFAULT_MODEL_REPO",
    "سوبيرتونيك_ونكنون_لانجواج": "supertonic.UNKNOWN_LANGUAGE",
}

IMPORT_MODULES = ['supertonic', 'supertonic.cli', 'supertonic.config', 'supertonic.core', 'supertonic.loader', 'supertonic.pipeline', 'supertonic.server.app', 'supertonic.server.audio', 'supertonic.server.routes', 'supertonic.server.schemas', 'supertonic.server.styles_store', 'supertonic.utils']
IMPORT_CHECK = r"(?<![\w.])(?:supertonic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUPERTONIC_HELP = [
    "# supertonic - مكتبة supertonic للغة APL",
]

_SUPERTONIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _supertonic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUPERTONIC_CONSTS:
        return SUPERTONIC_CONSTS[word]
    if word in SUPERTONIC_FUNCS:
        return SUPERTONIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUPERTONIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUPERTONIC_TOKEN.sub(_supertonic_replace, text)
