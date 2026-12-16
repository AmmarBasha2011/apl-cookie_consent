"""مولّد تلقائياً — مكتبة cookie_consent لـ APL.

مكتبة cookie_consent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cookie_consent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COOKIE_CONSENT_FUNCS = {
    "كوكي_كونسينت_ابس_كوكي_كونسينت_كونف": "cookie_consent.apps.CookieConsentConf",
    "كوكي_كونسينت_ميجراتيونس_0001_ينيتيال_ميجراتيون": "cookie_consent.migrations.0001_initial.Migration",
    "كوكي_كونسينت_ميجراتيونس_0002_اوتو_أضف_لوجيتيم_ميجراتيون": "cookie_consent.migrations.0002_auto__add_logitem.Migration",
    "كوكي_كونسينت_ميجراتيونس_0003_التير_كوكيجراوب_فارنام_ميجراتيون": "cookie_consent.migrations.0003_alter_cookiegroup_varname.Migration",
    "كوكي_كونسينت_ميجراتيونس_0004_كوكي_طبيعي_مفتاح_ميجراتيون": "cookie_consent.migrations.0004_cookie_natural_key.Migration",
    "كوكي_كونسينت_ميجراتيونس_0005_التير_كوكي_خيارات_التير_كوكيجراوب_خيارات_اند_مور_ميجراتيون": "cookie_consent.migrations.0005_alter_cookie_options_alter_cookiegroup_options_and_more.Migration",
}

COOKIE_CONSENT_CONSTS = {
}

IMPORT_MODULES = ['cookie_consent', 'cookie_consent.apps', 'cookie_consent.migrations.0001_initial', 'cookie_consent.migrations.0002_auto__add_logitem', 'cookie_consent.migrations.0003_alter_cookiegroup_varname', 'cookie_consent.migrations.0004_cookie_natural_key', 'cookie_consent.migrations.0005_alter_cookie_options_alter_cookiegroup_options_and_more']
IMPORT_CHECK = r"(?<![\w.])(?:cookie_consent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COOKIE_CONSENT_HELP = [
    "# cookie_consent - مكتبة cookie_consent للغة APL",
]

_COOKIE_CONSENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cookie_consent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COOKIE_CONSENT_CONSTS:
        return COOKIE_CONSENT_CONSTS[word]
    if word in COOKIE_CONSENT_FUNCS:
        return COOKIE_CONSENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COOKIE_CONSENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COOKIE_CONSENT_TOKEN.sub(_cookie_consent_replace, text)
