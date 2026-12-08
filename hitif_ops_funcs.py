"""مولّد تلقائياً — مكتبة hitif_ops لـ APL.

مكتبة hitif_ops للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hitif_ops، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HITIF_OPS_FUNCS = {
    "هيتيف_وبس_فيز_بلوتس_إنشاء_بلوت": "hitif_ops.viz.plots.create_plot",
    "هيتيف_وبس_فيز_بلوتس_بلوت_ديستريبوتيون": "hitif_ops.viz.plots.plot_distribution",
    "هيتيف_وبس_فيز_بلوتس_بلوت_كوريلاتيون": "hitif_ops.viz.plots.plot_correlation",
    "هيتيف_وبس_فيز_بلوتس_ساف_بلوت": "hitif_ops.viz.plots.save_plot",
    "هيتيف_وبس_فيز_تشارتس_إنشاء_داشبورد": "hitif_ops.viz.charts.create_dashboard",
    "هيتيف_وبس_فيز_تشارتس_إنشاء_سوبلوتس": "hitif_ops.viz.charts.create_subplots",
    "هيتيف_وبس_فيز_تشارتس_بلوت_وقت_سيريس": "hitif_ops.viz.charts.plot_time_series",
    "هيتيف_وبس_مل_بريبروسيسينج_احذف_اوتليرس": "hitif_ops.ml.preprocessing.remove_outliers",
    "هيتيف_وبس_مل_بريبروسيسينج_بريبروسيس_بيانات": "hitif_ops.ml.preprocessing.preprocess_data",
    "هيتيف_وبس_مل_بريبروسيسينج_قسّم_كاتيجوريكال_نوميريكال": "hitif_ops.ml.preprocessing.split_categorical_numerical",
    "هيتيف_وبس_مل_موديلس_ترين_موديل": "hitif_ops.ml.models.train_model",
    "هيتيف_وبس_مل_موديلس_يفالوات_موديل": "hitif_ops.ml.models.evaluate_model",
    "هيتيف_وبس_وتيلس_بيانات_وتيلس_بروسيس_فيليس": "hitif_ops.utils.data_utils.process_files",
    "هيتيف_وبس_وتيلس_بيانات_وتيلس_حمّل_بيانات": "hitif_ops.utils.data_utils.load_data",
    "هيتيف_وبس_وتيلس_بيانات_وتيلس_ساف_بيانات": "hitif_ops.utils.data_utils.save_data",
    "هيتيف_وبس_وتيلس_ملف_وتيلس_جلب_ملف_حجم": "hitif_ops.utils.file_utils.get_file_size",
    "هيتيف_وبس_وتيلس_ملف_وتيلس_جلب_ملف_قائمة": "hitif_ops.utils.file_utils.get_file_list",
    "هيتيف_وبس_وتيلس_ملف_وتيلس_جلب_ملف_يكستينسيون": "hitif_ops.utils.file_utils.get_file_extension",
    "هيتيف_وبس_وتيلس_ملف_وتيلس_هل_ملف_يمبتي": "hitif_ops.utils.file_utils.is_file_empty",
    "هيتيف_وبس_وتيلس_ملف_وتيلس_ينسور_ديريكتوري": "hitif_ops.utils.file_utils.ensure_directory",
}

HITIF_OPS_CONSTS = {
}

IMPORT_MODULES = ['hitif_ops', 'hitif_ops.ml.models', 'hitif_ops.ml.preprocessing', 'hitif_ops.utils.data_utils', 'hitif_ops.utils.file_utils', 'hitif_ops.viz.charts', 'hitif_ops.viz.plots']
IMPORT_CHECK = r"(?<![\w.])(?:hitif_ops)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HITIF_OPS_HELP = [
    "# hitif_ops - مكتبة hitif_ops للغة APL",
]

_HITIF_OPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hitif_ops_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HITIF_OPS_CONSTS:
        return HITIF_OPS_CONSTS[word]
    if word in HITIF_OPS_FUNCS:
        return HITIF_OPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HITIF_OPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HITIF_OPS_TOKEN.sub(_hitif_ops_replace, text)
