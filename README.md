Last updated: 2026-12-04

# مكتبة ada_url للغة APL

مكتبة ada_url للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ada_url`.

## التثبيت

```
عمار مكتبة تحميل ada_url
```

أو من داخل مشروعك:

```apl
استورد ada_url
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ada_url`، فلازم تكون متسطبة:

```
pip install ada-url
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 27، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ادا_ورل_ادا_ادابتير_URL` | `ada_url.ada_adapter.URL` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس` | `ada_url.ada_adapter.URLSearchParams` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_ألحق` | `ada_url.ada_adapter.URLSearchParams.append` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_احذف` | `ada_url.ada_adapter.URLSearchParams.delete` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_جلب` | `ada_url.ada_adapter.URLSearchParams.get` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_جلب_كل` | `ada_url.ada_adapter.URLSearchParams.get_all` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_رتّب` | `ada_url.ada_adapter.URLSearchParams.sort` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_ضبط` | `ada_url.ada_adapter.URLSearchParams.set` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_عناصر` | `ada_url.ada_adapter.URLSearchParams.items` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_قيم` | `ada_url.ada_adapter.URLSearchParams.values` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_مفاتيح` | `ada_url.ada_adapter.URLSearchParams.keys` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_يملك` | `ada_url.ada_adapter.URLSearchParams.has` | دالة |
| `ادا_ورل_ادا_ادابتير_URL_كان_بارس` | `ada_url.ada_adapter.URL.can_parse` | دالة |
| `ادا_ورل_ادا_ادابتير_اربط_ورل` | `ada_url.ada_adapter.join_url` | دالة |
| `ادا_ورل_ادا_ادابتير_بارس_اتريبوتيس` | `ada_url.ada_adapter.ParseAttributes` | دالة |
| `ادا_ورل_ادا_ادابتير_بارس_سيرتش_بارامس` | `ada_url.ada_adapter.parse_search_params` | دالة |
| `ادا_ورل_ادا_ادابتير_بارس_ورل` | `ada_url.ada_adapter.parse_url` | دالة |
| `ادا_ورل_ادا_ادابتير_تشيك_ورل` | `ada_url.ada_adapter.check_url` | دالة |
| `ادا_ورل_ادا_ادابتير_جلب_فيرسيون` | `ada_url.ada_adapter.get_version` | دالة |
| `ادا_ورل_ادا_ادابتير_ريبلاك_سيرتش_بارامس` | `ada_url.ada_adapter.replace_search_params` | دالة |
| `ادا_ورل_ادا_ادابتير_ريبلاك_ورل` | `ada_url.ada_adapter.replace_url` | دالة |
| `ادا_ورل_ادا_ادابتير_ستشيم_نوع` | `ada_url.ada_adapter.SchemeType` | دالة |
| `ادا_ورل_ادا_ادابتير_نورماليز_ورل` | `ada_url.ada_adapter.normalize_url` | دالة |
| `ادا_ورل_ادا_ادابتير_هوست_نوع` | `ada_url.ada_adapter.HostType` | دالة |
| `ادا_ورل_ادا_ادابتير_يدنا` | `ada_url.ada_adapter.idna` | دالة |
| `ادا_ورل_ادا_ادابتير_يدنا_ديكود` | `ada_url.ada_adapter.idna.decode` | دالة |
| `ادا_ورل_ادا_ادابتير_يدنا_ينكود` | `ada_url.ada_adapter.idna.encode` | دالة |
| `ادا_ورل_ادا_ادابتير_ستشيم_نوع_FILE` | `ada_url.ada_adapter.SchemeType.FILE` | ثابت |
| `ادا_ورل_ادا_ادابتير_ستشيم_نوع_FTP` | `ada_url.ada_adapter.SchemeType.FTP` | ثابت |
| `ادا_ورل_ادا_ادابتير_ستشيم_نوع_HTTP` | `ada_url.ada_adapter.SchemeType.HTTP` | ثابت |
| `ادا_ورل_ادا_ادابتير_ستشيم_نوع_HTTPS` | `ada_url.ada_adapter.SchemeType.HTTPS` | ثابت |
| `ادا_ورل_ادا_ادابتير_ستشيم_نوع_NOT_سبيسيال` | `ada_url.ada_adapter.SchemeType.NOT_SPECIAL` | ثابت |
| `ادا_ورل_ادا_ادابتير_ستشيم_نوع_WS` | `ada_url.ada_adapter.SchemeType.WS` | ثابت |
| `ادا_ورل_ادا_ادابتير_ستشيم_نوع_WSS` | `ada_url.ada_adapter.SchemeType.WSS` | ثابت |
| `ادا_ورل_ادا_ادابتير_هوست_نوع_IPV4` | `ada_url.ada_adapter.HostType.IPV4` | ثابت |
| `ادا_ورل_ادا_ادابتير_هوست_نوع_IPV6` | `ada_url.ada_adapter.HostType.IPV6` | ثابت |
| `ادا_ورل_ادا_ادابتير_هوست_نوع_افتراضي` | `ada_url.ada_adapter.HostType.DEFAULT` | ثابت |
