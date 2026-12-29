Last updated: 2026-12-07

# مكتبة mozversion للغة APL

مكتبة mozversion للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mozversion`.

## التثبيت

```
عمار مكتبة تحميل mozversion
```

أو من داخل مشروعك:

```apl
استورد mozversion
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mozversion`، فلازم تكون متسطبة:

```
pip install mozversion
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 12، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موزفيرسيون_موزفيرسيون_جلب_فيرسيون` | `mozversion.mozversion.get_version` | دالة |
| `موزفيرسيون_موزفيرسيون_فيرسيون` | `mozversion.mozversion.Version` | دالة |
| `موزفيرسيون_موزفيرسيون_فيرسيون_جلب_جيكو_معلومات` | `mozversion.mozversion.Version.get_gecko_info` | دالة |
| `موزفيرسيون_موزفيرسيون_كلي` | `mozversion.mozversion.cli` | دالة |
| `موزفيرسيون_موزفيرسيون_لوكال_فيرسيون` | `mozversion.mozversion.LocalVersion` | دالة |
| `موزفيرسيون_موزفيرسيون_لوكال_فيرسيون_تشيك_لوكاتيون` | `mozversion.mozversion.LocalVersion.check_location` | دالة |
| `موزفيرسيون_موزفيرسيون_لوكال_فينيك_فيرسيون` | `mozversion.mozversion.LocalFennecVersion` | دالة |
| `موزفيرسيون_موزفيرسيون_لوكال_فينيك_فيرسيون_جلب_جيكو_معلومات` | `mozversion.mozversion.LocalFennecVersion.get_gecko_info` | دالة |
| `موزفيرسيون_يرورس_اب_نوت_فاوند_خطأ` | `mozversion.errors.AppNotFoundError` | دالة |
| `موزفيرسيون_يرورس_ريموت_اب_نوت_فاوند_خطأ` | `mozversion.errors.RemoteAppNotFoundError` | دالة |
| `موزفيرسيون_يرورس_فيرسيون_خطأ` | `mozversion.errors.VersionError` | دالة |
| `موزفيرسيون_يرورس_لوكال_اب_نوت_فاوند_خطأ` | `mozversion.errors.LocalAppNotFoundError` | دالة |
