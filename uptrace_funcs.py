"""مولّد تلقائياً — مكتبة uptrace لـ APL.

مكتبة uptrace للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uptrace، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UPTRACE_FUNCS = {
    "وبتراك_تراسيس_كونفيجور_تراسيس": "uptrace.traces.configure_traces",
    "وبتراك_دسن_DSN": "uptrace.dsn.DSN",
    "وبتراك_دسن_بارس_دسن": "uptrace.dsn.parse_dsn",
    "وبتراك_ديسترو_وبتراك_ديسترو": "uptrace.distro.UptraceDistro",
    "وبتراك_كلينت_كلينت": "uptrace.client.Client",
    "وبتراك_كلينت_كلينت_تراك_ورل": "uptrace.client.Client.trace_url",
    "وبتراك_كلينت_كلينت_ريبورت_استثناء": "uptrace.client.Client.report_exception",
    "وبتراك_لوجس_كونفيجور_لوجس": "uptrace.logs.configure_logs",
    "وبتراك_ميتريكس_كونفيجور_ميتريكس": "uptrace.metrics.configure_metrics",
    "وبتراك_وبتراك_تراك_ورل": "uptrace.uptrace.trace_url",
    "وبتراك_وبتراك_ريبورت_استثناء": "uptrace.uptrace.report_exception",
    "وبتراك_وبتراك_شوتدون": "uptrace.uptrace.shutdown",
    "وبتراك_وبتراك_فورك_فلوش": "uptrace.uptrace.force_flush",
    "وبتراك_وبتراك_كونفيجور_وبينتيليميتري": "uptrace.uptrace.configure_opentelemetry",
    "وبتراك_وتيل_احذف_بريفيكس": "uptrace.util.remove_prefix",
    "وبتراك_يد_جينيراتور_وبتراك_يد_جينيراتور": "uptrace.id_generator.UptraceIdGenerator",
    "وبتراك_يد_جينيراتور_وبتراك_يد_جينيراتور_جينيرات_تراك_يد": "uptrace.id_generator.UptraceIdGenerator.generate_trace_id",
    "وبتراك_يد_جينيراتور_وبتراك_يد_جينيراتور_جينيرات_سبان_يد": "uptrace.id_generator.UptraceIdGenerator.generate_span_id",
}

UPTRACE_CONSTS = {
    "وبتراك_كلينت_DUMMY_SPAN_NAME": "uptrace.client.DUMMY_SPAN_NAME",
}

IMPORT_MODULES = ['uptrace', 'uptrace.client', 'uptrace.distro', 'uptrace.dsn', 'uptrace.id_generator', 'uptrace.logs', 'uptrace.metrics', 'uptrace.traces', 'uptrace.uptrace', 'uptrace.util']
IMPORT_CHECK = r"(?<![\w.])(?:uptrace)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UPTRACE_HELP = [
    "# uptrace - مكتبة uptrace للغة APL",
]

_UPTRACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uptrace_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UPTRACE_CONSTS:
        return UPTRACE_CONSTS[word]
    if word in UPTRACE_FUNCS:
        return UPTRACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UPTRACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UPTRACE_TOKEN.sub(_uptrace_replace, text)
