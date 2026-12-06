# مكتبة eventregistry للغة APL

مكتبة eventregistry للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `eventregistry`.

## التثبيت

```
عمار مكتبة تحميل eventregistry
```

أو من داخل مشروعك:

```apl
استورد eventregistry
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `eventregistry`، فلازم تكون متسطبة:

```
pip install eventregistry
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 54، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يفينتريجيستري_أساس_إنشاء_ستروكت_فروم_قاموس` | `eventregistry.Base.createStructFromDict` | دالة |
| `يفينتريجيستري_أساس_احذف_ينفاليد_تشارس` | `eventregistry.Base.removeInvalidChars` | دالة |
| `يفينتريجيستري_أساس_تري_بارس_صحيح` | `eventregistry.Base.tryParseInt` | دالة |
| `يفينتريجيستري_أساس_ديبريكاتيد` | `eventregistry.Base.deprecated` | دالة |
| `يفينتريجيستري_أساس_ستروكت` | `eventregistry.Base.Struct` | دالة |
| `يفينتريجيستري_أساس_ستروكت_يملك` | `eventregistry.Base.Struct.has` | دالة |
| `يفينتريجيستري_أساس_كويري` | `eventregistry.Base.Query` | دالة |
| `يفينتريجيستري_أساس_كويري_بارامس_أساس` | `eventregistry.Base.QueryParamsBase` | دالة |
| `يفينتريجيستري_أساس_كويري_بارامس_أساس_انسخ` | `eventregistry.Base.QueryParamsBase.copy` | دالة |
| `يفينتريجيستري_أساس_كويري_بارامس_أساس_ينكود_تاريخ` | `eventregistry.Base.QueryParamsBase.encodeDate` | دالة |
| `يفينتريجيستري_أساس_كويري_بارامس_أساس_ينكود_تاريخ_وقت` | `eventregistry.Base.QueryParamsBase.encodeDateTime` | دالة |
| `يفينتريجيستري_أساس_كويري_ريسولتس_تكرار` | `eventregistry.Base.QueryResultsIter` | دالة |
| `يفينتريجيستري_أساس_كويري_عناصر` | `eventregistry.Base.QueryItems` | دالة |
| `يفينتريجيستري_أساس_كويري_عناصر_AND` | `eventregistry.Base.QueryItems.AND` | دالة |
| `يفينتريجيستري_أساس_كويري_عناصر_OR` | `eventregistry.Base.QueryItems.OR` | دالة |
| `يفينتريجيستري_أساس_كويري_عناصر_جلب_عناصر` | `eventregistry.Base.QueryItems.getItems` | دالة |
| `يفينتريجيستري_أساس_كويري_عناصر_جلب_وبير` | `eventregistry.Base.QueryItems.getOper` | دالة |
| `يفينتريجيستري_أساس_يتيرابل_كويري` | `eventregistry.Base.IterableQuery` | دالة |
| `يفينتريجيستري_تريندس_تريندس_أساس` | `eventregistry.Trends.TrendsBase` | دالة |
| `يفينتريجيستري_تريندس_جلب_تريندينج_كاتيجوريس` | `eventregistry.Trends.GetTrendingCategories` | دالة |
| `يفينتريجيستري_تريندس_جلب_تريندينج_كوستوم_عناصر` | `eventregistry.Trends.GetTrendingCustomItems` | دالة |
| `يفينتريجيستري_تريندس_جلب_تريندينج_كونسيبت_جراوبس` | `eventregistry.Trends.GetTrendingConceptGroups` | دالة |
| `يفينتريجيستري_تريندس_جلب_تريندينج_كونسيبت_جراوبس_جلب_كونسيبت_كلاس_وريس` | `eventregistry.Trends.GetTrendingConceptGroups.getConceptClassUris` | دالة |
| `يفينتريجيستري_تريندس_جلب_تريندينج_كونسيبت_جراوبس_جلب_كونسيبت_نوع_جراوبس` | `eventregistry.Trends.GetTrendingConceptGroups.getConceptTypeGroups` | دالة |
| `يفينتريجيستري_تريندس_جلب_تريندينج_كونسيبتس` | `eventregistry.Trends.GetTrendingConcepts` | دالة |
| `يفينتريجيستري_ريسينت_جلب_ريسينت_ارتيكليس` | `eventregistry.Recent.GetRecentArticles` | دالة |
| `يفينتريجيستري_ريسينت_جلب_ريسينت_ارتيكليس_جلب_وبداتيس` | `eventregistry.Recent.GetRecentArticles.getUpdates` | دالة |
| `يفينتريجيستري_ريسينت_جلب_ريسينت_يفينتس` | `eventregistry.Recent.GetRecentEvents` | دالة |
| `يفينتريجيستري_ريسينت_جلب_ريسينت_يفينتس_جلب_وبداتيس` | `eventregistry.Recent.GetRecentEvents.getUpdates` | دالة |
| `يفينتريجيستري_كاونتس_جلب_كاونتس` | `eventregistry.Counts.GetCounts` | دالة |
| `يفينتريجيستري_كاونتس_جلب_كاونتس_يكس` | `eventregistry.Counts.GetCountsEx` | دالة |
| `يفينتريجيستري_كاونتس_كاونتس_أساس` | `eventregistry.Counts.CountsBase` | دالة |
| `يفينتريجيستري_معلومات_جلب_ساورك_إحصاءات` | `eventregistry.Info.GetSourceStats` | دالة |
| `يفينتريجيستري_معلومات_جلب_ساورك_إحصاءات_كويري_حسب_وري` | `eventregistry.Info.GetSourceStats.queryByUri` | دالة |
| `يفينتريجيستري_معلومات_جلب_ساورك_معلومات` | `eventregistry.Info.GetSourceInfo` | دالة |
| `يفينتريجيستري_معلومات_جلب_ساورك_معلومات_كويري_حسب_وري` | `eventregistry.Info.GetSourceInfo.queryByUri` | دالة |
| `يفينتريجيستري_معلومات_جلب_ساورك_معلومات_كويري_حسب_يد` | `eventregistry.Info.GetSourceInfo.queryById` | دالة |
| `يفينتريجيستري_معلومات_جلب_كاتيجوري_معلومات` | `eventregistry.Info.GetCategoryInfo` | دالة |
| `يفينتريجيستري_معلومات_جلب_كاتيجوري_معلومات_كويري_حسب_وري` | `eventregistry.Info.GetCategoryInfo.queryByUri` | دالة |
| `يفينتريجيستري_معلومات_جلب_كونسيبت_معلومات` | `eventregistry.Info.GetConceptInfo` | دالة |
| `يفينتريجيستري_يفينت_فور_نص_جلب_يفينت_فور_نص` | `eventregistry.EventForText.GetEventForText` | دالة |
| `يفينتريجيستري_يفينت_فور_نص_جلب_يفينت_فور_نص_كومبوت` | `eventregistry.EventForText.GetEventForText.compute` | دالة |
| `يفينتريجيستري_يكسيبتيونس_اكسيس_خطأ` | `eventregistry.Exceptions.AccessError` | دالة |
| `يفينتريجيستري_يكسيبتيونس_جلب_خطأ_كلاس_فور_ستاتوس_كود` | `eventregistry.Exceptions.getErrorClassForStatusCode` | دالة |
| `يفينتريجيستري_يكسيبتيونس_سيرفير_خطأ` | `eventregistry.Exceptions.ServerError` | دالة |
| `يفينتريجيستري_يكسيبتيونس_فوربيدين_خطأ` | `eventregistry.Exceptions.ForbiddenError` | دالة |
| `يفينتريجيستري_يكسيبتيونس_كويري_خطأ` | `eventregistry.Exceptions.QueryError` | دالة |
| `يفينتريجيستري_يكسيبتيونس_معدل_حد_خطأ` | `eventregistry.Exceptions.RateLimitError` | دالة |
| `يفينتريجيستري_يكسيبتيونس_نو_بيانات_خطأ` | `eventregistry.Exceptions.NoDataError` | دالة |
| `يفينتريجيستري_يكسيبتيونس_نيتورك_خطأ` | `eventregistry.Exceptions.NetworkError` | دالة |
| `يفينتريجيستري_يكسيبتيونس_وناوثوريزيد_خطأ` | `eventregistry.Exceptions.UnauthorizedError` | دالة |
| `يفينتريجيستري_يكسيبتيونس_يفينت_ريجيستري_خطأ` | `eventregistry.Exceptions.EventRegistryError` | دالة |
| `يفينتريجيستري_يكسيبتيونس_ينفاليد_ريسبونس_خطأ` | `eventregistry.Exceptions.InvalidResponseError` | دالة |
| `يفينتريجيستري_يكسيبتيونس_ينفاليد_ريكويست_خطأ` | `eventregistry.Exceptions.InvalidRequestError` | دالة |
| `يفينتريجيستري_MAX_RETRY_DELAY` | `eventregistry.MAX_RETRY_DELAY` | ثابت |
| `يفينتريجيستري_RETRY_BASE_DELAY` | `eventregistry.RETRY_BASE_DELAY` | ثابت |
