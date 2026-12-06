"""مولّد تلقائياً — مكتبة eventregistry لـ APL.

مكتبة eventregistry للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية eventregistry، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EVENTREGISTRY_FUNCS = {
    "يفينتريجيستري_أساس_إنشاء_ستروكت_فروم_قاموس": "eventregistry.Base.createStructFromDict",
    "يفينتريجيستري_أساس_احذف_ينفاليد_تشارس": "eventregistry.Base.removeInvalidChars",
    "يفينتريجيستري_أساس_تري_بارس_صحيح": "eventregistry.Base.tryParseInt",
    "يفينتريجيستري_أساس_ديبريكاتيد": "eventregistry.Base.deprecated",
    "يفينتريجيستري_أساس_ستروكت": "eventregistry.Base.Struct",
    "يفينتريجيستري_أساس_ستروكت_يملك": "eventregistry.Base.Struct.has",
    "يفينتريجيستري_أساس_كويري": "eventregistry.Base.Query",
    "يفينتريجيستري_أساس_كويري_بارامس_أساس": "eventregistry.Base.QueryParamsBase",
    "يفينتريجيستري_أساس_كويري_بارامس_أساس_انسخ": "eventregistry.Base.QueryParamsBase.copy",
    "يفينتريجيستري_أساس_كويري_بارامس_أساس_ينكود_تاريخ": "eventregistry.Base.QueryParamsBase.encodeDate",
    "يفينتريجيستري_أساس_كويري_بارامس_أساس_ينكود_تاريخ_وقت": "eventregistry.Base.QueryParamsBase.encodeDateTime",
    "يفينتريجيستري_أساس_كويري_ريسولتس_تكرار": "eventregistry.Base.QueryResultsIter",
    "يفينتريجيستري_أساس_كويري_عناصر": "eventregistry.Base.QueryItems",
    "يفينتريجيستري_أساس_كويري_عناصر_AND": "eventregistry.Base.QueryItems.AND",
    "يفينتريجيستري_أساس_كويري_عناصر_OR": "eventregistry.Base.QueryItems.OR",
    "يفينتريجيستري_أساس_كويري_عناصر_جلب_عناصر": "eventregistry.Base.QueryItems.getItems",
    "يفينتريجيستري_أساس_كويري_عناصر_جلب_وبير": "eventregistry.Base.QueryItems.getOper",
    "يفينتريجيستري_أساس_يتيرابل_كويري": "eventregistry.Base.IterableQuery",
    "يفينتريجيستري_تريندس_تريندس_أساس": "eventregistry.Trends.TrendsBase",
    "يفينتريجيستري_تريندس_جلب_تريندينج_كاتيجوريس": "eventregistry.Trends.GetTrendingCategories",
    "يفينتريجيستري_تريندس_جلب_تريندينج_كوستوم_عناصر": "eventregistry.Trends.GetTrendingCustomItems",
    "يفينتريجيستري_تريندس_جلب_تريندينج_كونسيبت_جراوبس": "eventregistry.Trends.GetTrendingConceptGroups",
    "يفينتريجيستري_تريندس_جلب_تريندينج_كونسيبت_جراوبس_جلب_كونسيبت_كلاس_وريس": "eventregistry.Trends.GetTrendingConceptGroups.getConceptClassUris",
    "يفينتريجيستري_تريندس_جلب_تريندينج_كونسيبت_جراوبس_جلب_كونسيبت_نوع_جراوبس": "eventregistry.Trends.GetTrendingConceptGroups.getConceptTypeGroups",
    "يفينتريجيستري_تريندس_جلب_تريندينج_كونسيبتس": "eventregistry.Trends.GetTrendingConcepts",
    "يفينتريجيستري_ريسينت_جلب_ريسينت_ارتيكليس": "eventregistry.Recent.GetRecentArticles",
    "يفينتريجيستري_ريسينت_جلب_ريسينت_ارتيكليس_جلب_وبداتيس": "eventregistry.Recent.GetRecentArticles.getUpdates",
    "يفينتريجيستري_ريسينت_جلب_ريسينت_يفينتس": "eventregistry.Recent.GetRecentEvents",
    "يفينتريجيستري_ريسينت_جلب_ريسينت_يفينتس_جلب_وبداتيس": "eventregistry.Recent.GetRecentEvents.getUpdates",
    "يفينتريجيستري_كاونتس_جلب_كاونتس": "eventregistry.Counts.GetCounts",
    "يفينتريجيستري_كاونتس_جلب_كاونتس_يكس": "eventregistry.Counts.GetCountsEx",
    "يفينتريجيستري_كاونتس_كاونتس_أساس": "eventregistry.Counts.CountsBase",
    "يفينتريجيستري_معلومات_جلب_ساورك_إحصاءات": "eventregistry.Info.GetSourceStats",
    "يفينتريجيستري_معلومات_جلب_ساورك_إحصاءات_كويري_حسب_وري": "eventregistry.Info.GetSourceStats.queryByUri",
    "يفينتريجيستري_معلومات_جلب_ساورك_معلومات": "eventregistry.Info.GetSourceInfo",
    "يفينتريجيستري_معلومات_جلب_ساورك_معلومات_كويري_حسب_وري": "eventregistry.Info.GetSourceInfo.queryByUri",
    "يفينتريجيستري_معلومات_جلب_ساورك_معلومات_كويري_حسب_يد": "eventregistry.Info.GetSourceInfo.queryById",
    "يفينتريجيستري_معلومات_جلب_كاتيجوري_معلومات": "eventregistry.Info.GetCategoryInfo",
    "يفينتريجيستري_معلومات_جلب_كاتيجوري_معلومات_كويري_حسب_وري": "eventregistry.Info.GetCategoryInfo.queryByUri",
    "يفينتريجيستري_معلومات_جلب_كونسيبت_معلومات": "eventregistry.Info.GetConceptInfo",
    "يفينتريجيستري_يفينت_فور_نص_جلب_يفينت_فور_نص": "eventregistry.EventForText.GetEventForText",
    "يفينتريجيستري_يفينت_فور_نص_جلب_يفينت_فور_نص_كومبوت": "eventregistry.EventForText.GetEventForText.compute",
    "يفينتريجيستري_يكسيبتيونس_اكسيس_خطأ": "eventregistry.Exceptions.AccessError",
    "يفينتريجيستري_يكسيبتيونس_جلب_خطأ_كلاس_فور_ستاتوس_كود": "eventregistry.Exceptions.getErrorClassForStatusCode",
    "يفينتريجيستري_يكسيبتيونس_سيرفير_خطأ": "eventregistry.Exceptions.ServerError",
    "يفينتريجيستري_يكسيبتيونس_فوربيدين_خطأ": "eventregistry.Exceptions.ForbiddenError",
    "يفينتريجيستري_يكسيبتيونس_كويري_خطأ": "eventregistry.Exceptions.QueryError",
    "يفينتريجيستري_يكسيبتيونس_معدل_حد_خطأ": "eventregistry.Exceptions.RateLimitError",
    "يفينتريجيستري_يكسيبتيونس_نو_بيانات_خطأ": "eventregistry.Exceptions.NoDataError",
    "يفينتريجيستري_يكسيبتيونس_نيتورك_خطأ": "eventregistry.Exceptions.NetworkError",
    "يفينتريجيستري_يكسيبتيونس_وناوثوريزيد_خطأ": "eventregistry.Exceptions.UnauthorizedError",
    "يفينتريجيستري_يكسيبتيونس_يفينت_ريجيستري_خطأ": "eventregistry.Exceptions.EventRegistryError",
    "يفينتريجيستري_يكسيبتيونس_ينفاليد_ريسبونس_خطأ": "eventregistry.Exceptions.InvalidResponseError",
    "يفينتريجيستري_يكسيبتيونس_ينفاليد_ريكويست_خطأ": "eventregistry.Exceptions.InvalidRequestError",
}

EVENTREGISTRY_CONSTS = {
    "يفينتريجيستري_MAX_RETRY_DELAY": "eventregistry.MAX_RETRY_DELAY",
    "يفينتريجيستري_RETRY_BASE_DELAY": "eventregistry.RETRY_BASE_DELAY",
}

IMPORT_MODULES = ['eventregistry', 'eventregistry.Analytics', 'eventregistry.Base', 'eventregistry.Counts', 'eventregistry.EventForText', 'eventregistry.EventRegistry', 'eventregistry.Exceptions', 'eventregistry.Info', 'eventregistry.Query', 'eventregistry.QueryArticle', 'eventregistry.QueryArticles', 'eventregistry.QueryEvent', 'eventregistry.QueryEvents', 'eventregistry.QueryMentions', 'eventregistry.QueryStory', 'eventregistry.Recent', 'eventregistry.ReturnInfo', 'eventregistry.TopicPage', 'eventregistry.Trends']
IMPORT_CHECK = r"(?<![\w.])(?:eventregistry)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EVENTREGISTRY_HELP = [
    "# eventregistry - مكتبة eventregistry للغة APL",
]

_EVENTREGISTRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eventregistry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EVENTREGISTRY_CONSTS:
        return EVENTREGISTRY_CONSTS[word]
    if word in EVENTREGISTRY_FUNCS:
        return EVENTREGISTRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EVENTREGISTRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EVENTREGISTRY_TOKEN.sub(_eventregistry_replace, text)
