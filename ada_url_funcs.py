"""مولّد تلقائياً — مكتبة ada_url لـ APL.

مكتبة ada_url للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ada_url، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADA_URL_FUNCS = {
    "ادا_ورل_ادا_ادابتير_URL": "ada_url.ada_adapter.URL",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس": "ada_url.ada_adapter.URLSearchParams",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_ألحق": "ada_url.ada_adapter.URLSearchParams.append",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_احذف": "ada_url.ada_adapter.URLSearchParams.delete",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_جلب": "ada_url.ada_adapter.URLSearchParams.get",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_جلب_كل": "ada_url.ada_adapter.URLSearchParams.get_all",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_رتّب": "ada_url.ada_adapter.URLSearchParams.sort",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_ضبط": "ada_url.ada_adapter.URLSearchParams.set",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_عناصر": "ada_url.ada_adapter.URLSearchParams.items",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_قيم": "ada_url.ada_adapter.URLSearchParams.values",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_مفاتيح": "ada_url.ada_adapter.URLSearchParams.keys",
    "ادا_ورل_ادا_ادابتير_URL_سيرتش_بارامس_يملك": "ada_url.ada_adapter.URLSearchParams.has",
    "ادا_ورل_ادا_ادابتير_URL_كان_بارس": "ada_url.ada_adapter.URL.can_parse",
    "ادا_ورل_ادا_ادابتير_اربط_ورل": "ada_url.ada_adapter.join_url",
    "ادا_ورل_ادا_ادابتير_بارس_اتريبوتيس": "ada_url.ada_adapter.ParseAttributes",
    "ادا_ورل_ادا_ادابتير_بارس_سيرتش_بارامس": "ada_url.ada_adapter.parse_search_params",
    "ادا_ورل_ادا_ادابتير_بارس_ورل": "ada_url.ada_adapter.parse_url",
    "ادا_ورل_ادا_ادابتير_تشيك_ورل": "ada_url.ada_adapter.check_url",
    "ادا_ورل_ادا_ادابتير_جلب_فيرسيون": "ada_url.ada_adapter.get_version",
    "ادا_ورل_ادا_ادابتير_ريبلاك_سيرتش_بارامس": "ada_url.ada_adapter.replace_search_params",
    "ادا_ورل_ادا_ادابتير_ريبلاك_ورل": "ada_url.ada_adapter.replace_url",
    "ادا_ورل_ادا_ادابتير_ستشيم_نوع": "ada_url.ada_adapter.SchemeType",
    "ادا_ورل_ادا_ادابتير_نورماليز_ورل": "ada_url.ada_adapter.normalize_url",
    "ادا_ورل_ادا_ادابتير_هوست_نوع": "ada_url.ada_adapter.HostType",
    "ادا_ورل_ادا_ادابتير_يدنا": "ada_url.ada_adapter.idna",
    "ادا_ورل_ادا_ادابتير_يدنا_ديكود": "ada_url.ada_adapter.idna.decode",
    "ادا_ورل_ادا_ادابتير_يدنا_ينكود": "ada_url.ada_adapter.idna.encode",
}

ADA_URL_CONSTS = {
    "ادا_ورل_ادا_ادابتير_ستشيم_نوع_FILE": "ada_url.ada_adapter.SchemeType.FILE",
    "ادا_ورل_ادا_ادابتير_ستشيم_نوع_FTP": "ada_url.ada_adapter.SchemeType.FTP",
    "ادا_ورل_ادا_ادابتير_ستشيم_نوع_HTTP": "ada_url.ada_adapter.SchemeType.HTTP",
    "ادا_ورل_ادا_ادابتير_ستشيم_نوع_HTTPS": "ada_url.ada_adapter.SchemeType.HTTPS",
    "ادا_ورل_ادا_ادابتير_ستشيم_نوع_NOT_سبيسيال": "ada_url.ada_adapter.SchemeType.NOT_SPECIAL",
    "ادا_ورل_ادا_ادابتير_ستشيم_نوع_WS": "ada_url.ada_adapter.SchemeType.WS",
    "ادا_ورل_ادا_ادابتير_ستشيم_نوع_WSS": "ada_url.ada_adapter.SchemeType.WSS",
    "ادا_ورل_ادا_ادابتير_هوست_نوع_IPV4": "ada_url.ada_adapter.HostType.IPV4",
    "ادا_ورل_ادا_ادابتير_هوست_نوع_IPV6": "ada_url.ada_adapter.HostType.IPV6",
    "ادا_ورل_ادا_ادابتير_هوست_نوع_افتراضي": "ada_url.ada_adapter.HostType.DEFAULT",
}

IMPORT_MODULES = ['ada_url', 'ada_url.ada_adapter']
IMPORT_CHECK = r"(?<![\w.])(?:ada_url)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADA_URL_HELP = [
    "# ada_url - مكتبة ada_url للغة APL",
]

_ADA_URL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ada_url_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADA_URL_CONSTS:
        return ADA_URL_CONSTS[word]
    if word in ADA_URL_FUNCS:
        return ADA_URL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADA_URL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADA_URL_TOKEN.sub(_ada_url_replace, text)
