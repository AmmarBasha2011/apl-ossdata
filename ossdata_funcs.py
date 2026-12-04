"""مولّد تلقائياً — مكتبة ossdata لـ APL.

مكتبة ossdata للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ossdata، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSSDATA_FUNCS = {
    "وسداتا_باكيند_ناس_تاريخ_ووقت_سيرياليزير": "ossdata.backend.nas.datetime_serializer",
    "وسداتا_باكيند_ناس_جلب_عنصر": "ossdata.backend.nas.get_item",
    "وسداتا_باكيند_ناس_جلب_كل_داتاسيتس": "ossdata.backend.nas.get_all_datasets",
    "وسداتا_باكيند_ناس_جلب_كل_فيرسيونس": "ossdata.backend.nas.get_all_versions",
    "وسداتا_باكيند_ناس_جلب_كل_ينستانك_يدس": "ossdata.backend.nas.get_all_instance_ids",
    "وسداتا_باكيند_ناس_قائمة_دير": "ossdata.backend.nas.list_dir",
    "وسداتا_باكيند_ناس_قائمة_وبجيكتس": "ossdata.backend.nas.list_objects",
    "وسداتا_باكيند_ناس_وبلود": "ossdata.backend.nas.upload",
    "وسداتا_باكيند_وس_إعادة_محاولة": "ossdata.backend.oss.retry",
    "وسداتا_باكيند_وس_تاريخ_ووقت_سيرياليزير": "ossdata.backend.oss.datetime_serializer",
    "وسداتا_باكيند_وس_جلب_عناصر_باتش": "ossdata.backend.oss.get_items_batch",
    "وسداتا_باكيند_وس_جلب_عنصر": "ossdata.backend.oss.get_item",
    "وسداتا_باكيند_وس_جلب_كل_داتاسيتس": "ossdata.backend.oss.get_all_datasets",
    "وسداتا_باكيند_وس_جلب_كل_فيرسيونس": "ossdata.backend.oss.get_all_versions",
    "وسداتا_باكيند_وس_جلب_كل_ينستانك_يدس": "ossdata.backend.oss.get_all_instance_ids",
    "وسداتا_باكيند_وس_جلب_كلينت": "ossdata.backend.oss.get_client",
    "وسداتا_باكيند_وس_قائمة_دير": "ossdata.backend.oss.list_dir",
    "وسداتا_باكيند_وس_قائمة_وبجيكتس": "ossdata.backend.oss.list_objects",
    "وسداتا_باكيند_وس_وبلود": "ossdata.backend.oss.upload",
    "وسداتا_كلي_جلب_عنصر_غلاف": "ossdata.cli.get_item_wrapper",
    "وسداتا_كلي_دونلود_سينجل_داتاسيت": "ossdata.cli.download_single_dataset",
    "وسداتا_كلي_دونلود_مولتيبل_داتاسيتس": "ossdata.cli.download_multiple_datasets",
    "وسداتا_كلي_مين": "ossdata.cli.main",
    "وسداتا_كلي_هاندل_جلب": "ossdata.cli.handle_get",
    "وسداتا_كلي_هاندل_دونلود": "ossdata.cli.handle_download",
    "وسداتا_كلي_هاندل_لس": "ossdata.cli.handle_ls",
    "وسداتا_كلي_هاندل_وبلود": "ossdata.cli.handle_upload",
    "وسداتا_كلي_وبلود_سينجل_داتاسيت": "ossdata.cli.upload_single_dataset",
    "وسداتا_كور_جلب_عناصر_باتش": "ossdata.core.get_items_batch",
    "وسداتا_كور_جلب_عنصر": "ossdata.core.get_item",
    "وسداتا_كور_جلب_كل_داتاسيتس": "ossdata.core.get_all_datasets",
    "وسداتا_كور_جلب_كل_فيرسيونس": "ossdata.core.get_all_versions",
    "وسداتا_كور_جلب_كل_ينستانك_يدس": "ossdata.core.get_all_instance_ids",
    "وسداتا_كور_قائمة_دير": "ossdata.core.list_dir",
    "وسداتا_كور_قائمة_وبجيكتس": "ossdata.core.list_objects",
    "وسداتا_كور_وبلود": "ossdata.core.upload",
    "وسداتا_كور_وبلود_إلى_وس": "ossdata.core.upload_to_oss",
}

OSSDATA_CONSTS = {
    "وسداتا_OSS_بوكيت": "ossdata.OSS_BUCKET",
    "وسداتا_OSS_داتاسيت_PATH": "ossdata.OSS_DATASET_PATH",
    "وسداتا_باكيند_ناس_NAS_داتاسيت_PATH": "ossdata.backend.nas.NAS_DATASET_PATH",
    "وسداتا_باكيند_وس_OSS_بوكيت": "ossdata.backend.oss.OSS_BUCKET",
    "وسداتا_باكيند_وس_OSS_داتاسيت_PATH": "ossdata.backend.oss.OSS_DATASET_PATH",
    "وسداتا_كلي_OSS_داتاسيت_PATH": "ossdata.cli.OSS_DATASET_PATH",
    "وسداتا_كور_OSS_بوكيت": "ossdata.core.OSS_BUCKET",
    "وسداتا_كور_OSS_داتاسيت_PATH": "ossdata.core.OSS_DATASET_PATH",
}

IMPORT_MODULES = ['ossdata', 'ossdata.backend.nas', 'ossdata.backend.oss', 'ossdata.cli', 'ossdata.core']
IMPORT_CHECK = r"(?<![\w.])(?:ossdata)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSSDATA_HELP = [
    "# ossdata - مكتبة ossdata للغة APL",
]

_OSSDATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ossdata_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSSDATA_CONSTS:
        return OSSDATA_CONSTS[word]
    if word in OSSDATA_FUNCS:
        return OSSDATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSSDATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSSDATA_TOKEN.sub(_ossdata_replace, text)
