# مكتبة ossdata للغة APL

مكتبة ossdata للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ossdata`.

## التثبيت

```
عمار مكتبة تحميل ossdata
```

أو من داخل مشروعك:

```apl
استورد ossdata
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ossdata`، فلازم تكون متسطبة:

```
pip install ossdata
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 37، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسداتا_باكيند_ناس_تاريخ_ووقت_سيرياليزير` | `ossdata.backend.nas.datetime_serializer` | دالة |
| `وسداتا_باكيند_ناس_جلب_عنصر` | `ossdata.backend.nas.get_item` | دالة |
| `وسداتا_باكيند_ناس_جلب_كل_داتاسيتس` | `ossdata.backend.nas.get_all_datasets` | دالة |
| `وسداتا_باكيند_ناس_جلب_كل_فيرسيونس` | `ossdata.backend.nas.get_all_versions` | دالة |
| `وسداتا_باكيند_ناس_جلب_كل_ينستانك_يدس` | `ossdata.backend.nas.get_all_instance_ids` | دالة |
| `وسداتا_باكيند_ناس_قائمة_دير` | `ossdata.backend.nas.list_dir` | دالة |
| `وسداتا_باكيند_ناس_قائمة_وبجيكتس` | `ossdata.backend.nas.list_objects` | دالة |
| `وسداتا_باكيند_ناس_وبلود` | `ossdata.backend.nas.upload` | دالة |
| `وسداتا_باكيند_وس_إعادة_محاولة` | `ossdata.backend.oss.retry` | دالة |
| `وسداتا_باكيند_وس_تاريخ_ووقت_سيرياليزير` | `ossdata.backend.oss.datetime_serializer` | دالة |
| `وسداتا_باكيند_وس_جلب_عناصر_باتش` | `ossdata.backend.oss.get_items_batch` | دالة |
| `وسداتا_باكيند_وس_جلب_عنصر` | `ossdata.backend.oss.get_item` | دالة |
| `وسداتا_باكيند_وس_جلب_كل_داتاسيتس` | `ossdata.backend.oss.get_all_datasets` | دالة |
| `وسداتا_باكيند_وس_جلب_كل_فيرسيونس` | `ossdata.backend.oss.get_all_versions` | دالة |
| `وسداتا_باكيند_وس_جلب_كل_ينستانك_يدس` | `ossdata.backend.oss.get_all_instance_ids` | دالة |
| `وسداتا_باكيند_وس_جلب_كلينت` | `ossdata.backend.oss.get_client` | دالة |
| `وسداتا_باكيند_وس_قائمة_دير` | `ossdata.backend.oss.list_dir` | دالة |
| `وسداتا_باكيند_وس_قائمة_وبجيكتس` | `ossdata.backend.oss.list_objects` | دالة |
| `وسداتا_باكيند_وس_وبلود` | `ossdata.backend.oss.upload` | دالة |
| `وسداتا_كلي_جلب_عنصر_غلاف` | `ossdata.cli.get_item_wrapper` | دالة |
| `وسداتا_كلي_دونلود_سينجل_داتاسيت` | `ossdata.cli.download_single_dataset` | دالة |
| `وسداتا_كلي_دونلود_مولتيبل_داتاسيتس` | `ossdata.cli.download_multiple_datasets` | دالة |
| `وسداتا_كلي_مين` | `ossdata.cli.main` | دالة |
| `وسداتا_كلي_هاندل_جلب` | `ossdata.cli.handle_get` | دالة |
| `وسداتا_كلي_هاندل_دونلود` | `ossdata.cli.handle_download` | دالة |
| `وسداتا_كلي_هاندل_لس` | `ossdata.cli.handle_ls` | دالة |
| `وسداتا_كلي_هاندل_وبلود` | `ossdata.cli.handle_upload` | دالة |
| `وسداتا_كلي_وبلود_سينجل_داتاسيت` | `ossdata.cli.upload_single_dataset` | دالة |
| `وسداتا_كور_جلب_عناصر_باتش` | `ossdata.core.get_items_batch` | دالة |
| `وسداتا_كور_جلب_عنصر` | `ossdata.core.get_item` | دالة |
| `وسداتا_كور_جلب_كل_داتاسيتس` | `ossdata.core.get_all_datasets` | دالة |
| `وسداتا_كور_جلب_كل_فيرسيونس` | `ossdata.core.get_all_versions` | دالة |
| `وسداتا_كور_جلب_كل_ينستانك_يدس` | `ossdata.core.get_all_instance_ids` | دالة |
| `وسداتا_كور_قائمة_دير` | `ossdata.core.list_dir` | دالة |
| `وسداتا_كور_قائمة_وبجيكتس` | `ossdata.core.list_objects` | دالة |
| `وسداتا_كور_وبلود` | `ossdata.core.upload` | دالة |
| `وسداتا_كور_وبلود_إلى_وس` | `ossdata.core.upload_to_oss` | دالة |
| `وسداتا_OSS_بوكيت` | `ossdata.OSS_BUCKET` | ثابت |
| `وسداتا_OSS_داتاسيت_PATH` | `ossdata.OSS_DATASET_PATH` | ثابت |
| `وسداتا_باكيند_ناس_NAS_داتاسيت_PATH` | `ossdata.backend.nas.NAS_DATASET_PATH` | ثابت |
| `وسداتا_باكيند_وس_OSS_بوكيت` | `ossdata.backend.oss.OSS_BUCKET` | ثابت |
| `وسداتا_باكيند_وس_OSS_داتاسيت_PATH` | `ossdata.backend.oss.OSS_DATASET_PATH` | ثابت |
| `وسداتا_كلي_OSS_داتاسيت_PATH` | `ossdata.cli.OSS_DATASET_PATH` | ثابت |
| `وسداتا_كور_OSS_بوكيت` | `ossdata.core.OSS_BUCKET` | ثابت |
| `وسداتا_كور_OSS_داتاسيت_PATH` | `ossdata.core.OSS_DATASET_PATH` | ثابت |
