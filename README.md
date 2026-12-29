Last updated: 2026-12-07

# مكتبة uptrace للغة APL

مكتبة uptrace للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `uptrace`.

## التثبيت

```
عمار مكتبة تحميل uptrace
```

أو من داخل مشروعك:

```apl
استورد uptrace
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `uptrace`، فلازم تكون متسطبة:

```
pip install uptrace
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 18، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبتراك_تراسيس_كونفيجور_تراسيس` | `uptrace.traces.configure_traces` | دالة |
| `وبتراك_دسن_DSN` | `uptrace.dsn.DSN` | دالة |
| `وبتراك_دسن_بارس_دسن` | `uptrace.dsn.parse_dsn` | دالة |
| `وبتراك_ديسترو_وبتراك_ديسترو` | `uptrace.distro.UptraceDistro` | دالة |
| `وبتراك_كلينت_كلينت` | `uptrace.client.Client` | دالة |
| `وبتراك_كلينت_كلينت_تراك_ورل` | `uptrace.client.Client.trace_url` | دالة |
| `وبتراك_كلينت_كلينت_ريبورت_استثناء` | `uptrace.client.Client.report_exception` | دالة |
| `وبتراك_لوجس_كونفيجور_لوجس` | `uptrace.logs.configure_logs` | دالة |
| `وبتراك_ميتريكس_كونفيجور_ميتريكس` | `uptrace.metrics.configure_metrics` | دالة |
| `وبتراك_وبتراك_تراك_ورل` | `uptrace.uptrace.trace_url` | دالة |
| `وبتراك_وبتراك_ريبورت_استثناء` | `uptrace.uptrace.report_exception` | دالة |
| `وبتراك_وبتراك_شوتدون` | `uptrace.uptrace.shutdown` | دالة |
| `وبتراك_وبتراك_فورك_فلوش` | `uptrace.uptrace.force_flush` | دالة |
| `وبتراك_وبتراك_كونفيجور_وبينتيليميتري` | `uptrace.uptrace.configure_opentelemetry` | دالة |
| `وبتراك_وتيل_احذف_بريفيكس` | `uptrace.util.remove_prefix` | دالة |
| `وبتراك_يد_جينيراتور_وبتراك_يد_جينيراتور` | `uptrace.id_generator.UptraceIdGenerator` | دالة |
| `وبتراك_يد_جينيراتور_وبتراك_يد_جينيراتور_جينيرات_تراك_يد` | `uptrace.id_generator.UptraceIdGenerator.generate_trace_id` | دالة |
| `وبتراك_يد_جينيراتور_وبتراك_يد_جينيراتور_جينيرات_سبان_يد` | `uptrace.id_generator.UptraceIdGenerator.generate_span_id` | دالة |
| `وبتراك_كلينت_DUMMY_SPAN_NAME` | `uptrace.client.DUMMY_SPAN_NAME` | ثابت |
