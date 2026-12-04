"""مولّد تلقائياً — مكتبة pyluach لـ APL.

مكتبة pyluach للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyluach، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLUACH_FUNCS = {
    "بيلواتش_بارشيوس_بارشاتابل": "pyluach.parshios.parshatable",
    "بيلواتش_بارشيوس_جيتبارشا": "pyluach.parshios.getparsha",
    "بيلواتش_بارشيوس_جيتبارشا_نص": "pyluach.parshios.getparsha_string",
    "بيلواتش_بارشيوس_فاور_بارشيوس": "pyluach.parshios.four_parshios",
    "بيلواتش_بارشيوس_يتيربارشيوس": "pyluach.parshios.iterparshios",
    "بيلواتش_داتيس_أساس_تاريخ": "pyluach.dates.BaseDate",
    "بيلواتش_داتيس_أساس_تاريخ_إلى_هيب": "pyluach.dates.BaseDate.to_heb",
    "بيلواتش_داتيس_أساس_تاريخ_شابوس": "pyluach.dates.BaseDate.shabbos",
    "بيلواتش_داتيس_أساس_تاريخ_فاست_يوم": "pyluach.dates.BaseDate.fast_day",
    "بيلواتش_داتيس_أساس_تاريخ_فيستيفال": "pyluach.dates.BaseDate.festival",
    "بيلواتش_داتيس_أساس_تاريخ_هوليدي": "pyluach.dates.BaseDate.holiday",
    "بيلواتش_داتيس_أساس_تاريخ_ويكدي": "pyluach.dates.BaseDate.weekday",
    "بيلواتش_داتيس_أساس_تاريخ_يسويكدي": "pyluach.dates.BaseDate.isoweekday",
    "بيلواتش_داتيس_جريجوريان_تاريخ": "pyluach.dates.GregorianDate",
    "بيلواتش_داتيس_جريجوريان_تاريخ_إلى_بيدات": "pyluach.dates.GregorianDate.to_pydate",
    "بيلواتش_داتيس_جريجوريان_تاريخ_إلى_جد": "pyluach.dates.GregorianDate.to_jd",
    "بيلواتش_داتيس_جريجوريان_تاريخ_إلى_هيب": "pyluach.dates.GregorianDate.to_heb",
    "بيلواتش_داتيس_جريجوريان_تاريخ_تودي": "pyluach.dates.GregorianDate.today",
    "بيلواتش_داتيس_جريجوريان_تاريخ_سترفتيم": "pyluach.dates.GregorianDate.strftime",
    "بيلواتش_داتيس_جريجوريان_تاريخ_فروم_بيدات": "pyluach.dates.GregorianDate.from_pydate",
    "بيلواتش_داتيس_جريجوريان_تاريخ_هل_ليب": "pyluach.dates.GregorianDate.is_leap",
    "بيلواتش_داتيس_جوليان_يوم": "pyluach.dates.JulianDay",
    "بيلواتش_داتيس_جوليان_يوم_إلى_بيدات": "pyluach.dates.JulianDay.to_pydate",
    "بيلواتش_داتيس_جوليان_يوم_إلى_جريج": "pyluach.dates.JulianDay.to_greg",
    "بيلواتش_داتيس_جوليان_يوم_إلى_هيب": "pyluach.dates.JulianDay.to_heb",
    "بيلواتش_داتيس_جوليان_يوم_تودي": "pyluach.dates.JulianDay.today",
    "بيلواتش_داتيس_جوليان_يوم_فروم_بيدات": "pyluach.dates.JulianDay.from_pydate",
    "بيلواتش_داتيس_راوندينج": "pyluach.dates.Rounding",
    "بيلواتش_داتيس_كاليندار_تاريخ_ميكسين": "pyluach.dates.CalendarDateMixin",
    "بيلواتش_داتيس_كاليندار_تاريخ_ميكسين_ريبلاك": "pyluach.dates.CalendarDateMixin.replace",
    "بيلواتش_داتيس_كاليندار_تاريخ_ميكسين_صف": "pyluach.dates.CalendarDateMixin.tuple",
    "بيلواتش_داتيس_كاليندار_تاريخ_ميكسين_قاموس": "pyluach.dates.CalendarDateMixin.dict",
    "بيلواتش_داتيس_هيبريو_تاريخ": "pyluach.dates.HebrewDate",
    "بيلواتش_داتيس_هيبريو_تاريخ_أضف": "pyluach.dates.HebrewDate.add",
    "بيلواتش_داتيس_هيبريو_تاريخ_إلى_بيدات": "pyluach.dates.HebrewDate.to_pydate",
    "بيلواتش_داتيس_هيبريو_تاريخ_إلى_جد": "pyluach.dates.HebrewDate.to_jd",
    "بيلواتش_داتيس_هيبريو_تاريخ_إلى_جريج": "pyluach.dates.HebrewDate.to_greg",
    "بيلواتش_داتيس_هيبريو_تاريخ_إلى_هيب": "pyluach.dates.HebrewDate.to_heb",
    "بيلواتش_داتيس_هيبريو_تاريخ_تودي": "pyluach.dates.HebrewDate.today",
    "بيلواتش_داتيس_هيبريو_تاريخ_سوبتراكت": "pyluach.dates.HebrewDate.subtract",
    "بيلواتش_داتيس_هيبريو_تاريخ_شهر_اسم": "pyluach.dates.HebrewDate.month_name",
    "بيلواتش_داتيس_هيبريو_تاريخ_فروم_بيدات": "pyluach.dates.HebrewDate.from_pydate",
    "بيلواتش_داتيس_هيبريو_تاريخ_هيبريو_تاريخ_نص": "pyluach.dates.HebrewDate.hebrew_date_string",
    "بيلواتش_داتيس_هيبريو_تاريخ_هيبريو_سنة": "pyluach.dates.HebrewDate.hebrew_year",
    "بيلواتش_داتيس_هيبريو_تاريخ_هيبريو_يوم": "pyluach.dates.HebrewDate.hebrew_day",
    "بيلواتش_هيبريوكال_إلى_هيبريو_نوميرال": "pyluach.hebrewcal.to_hebrew_numeral",
    "بيلواتش_هيبريوكال_سنة": "pyluach.hebrewcal.Year",
    "بيلواتش_هيبريوكال_سنة_سنة_نص": "pyluach.hebrewcal.Year.year_string",
    "بيلواتش_هيبريوكال_سنة_فروم_بيدات": "pyluach.hebrewcal.Year.from_pydate",
    "بيلواتش_هيبريوكال_سنة_فروم_تاريخ": "pyluach.hebrewcal.Year.from_date",
    "بيلواتش_هيبريوكال_سنة_مونثسكاونت": "pyluach.hebrewcal.Year.monthscount",
    "بيلواتش_هيبريوكال_سنة_يتيرداتيس": "pyluach.hebrewcal.Year.iterdates",
    "بيلواتش_هيبريوكال_سنة_يتيرديس": "pyluach.hebrewcal.Year.iterdays",
    "بيلواتش_هيبريوكال_سنة_يتيرمونثس": "pyluach.hebrewcal.Year.itermonths",
    "بيلواتش_هيبريوكال_شهر": "pyluach.hebrewcal.Month",
    "بيلواتش_هيبريوكال_شهر_ستارتينج_ويكدي": "pyluach.hebrewcal.Month.starting_weekday",
    "بيلواتش_هيبريوكال_شهر_شهر_اسم": "pyluach.hebrewcal.Month.month_name",
    "بيلواتش_هيبريوكال_شهر_شهر_نص": "pyluach.hebrewcal.Month.month_string",
    "بيلواتش_هيبريوكال_شهر_فروم_بيدات": "pyluach.hebrewcal.Month.from_pydate",
    "بيلواتش_هيبريوكال_شهر_فروم_تاريخ": "pyluach.hebrewcal.Month.from_date",
    "بيلواتش_هيبريوكال_شهر_مولاد": "pyluach.hebrewcal.Month.molad",
    "بيلواتش_هيبريوكال_شهر_مولاد_اناونسيمينت": "pyluach.hebrewcal.Month.molad_announcement",
    "بيلواتش_هيبريوكال_شهر_يتيرداتيس": "pyluach.hebrewcal.Month.iterdates",
    "بيلواتش_هيبريوكال_فاست_يوم": "pyluach.hebrewcal.fast_day",
    "بيلواتش_هيبريوكال_فيستيفال": "pyluach.hebrewcal.festival",
    "بيلواتش_هيبريوكال_هوليدي": "pyluach.hebrewcal.holiday",
    "بيلواتش_هيبريوكال_هيبريو_HTML_كاليندار": "pyluach.hebrewcal.HebrewHTMLCalendar",
    "بيلواتش_هيبريوكال_هيبريو_HTML_كاليندار_فورماتدي": "pyluach.hebrewcal.HebrewHTMLCalendar.formatday",
    "بيلواتش_هيبريوكال_هيبريو_HTML_كاليندار_فورماتمونث": "pyluach.hebrewcal.HebrewHTMLCalendar.formatmonth",
    "بيلواتش_هيبريوكال_هيبريو_HTML_كاليندار_فورماتمونثنام": "pyluach.hebrewcal.HebrewHTMLCalendar.formatmonthname",
    "بيلواتش_هيبريوكال_هيبريو_HTML_كاليندار_فورماتويكدي": "pyluach.hebrewcal.HebrewHTMLCalendar.formatweekday",
    "بيلواتش_هيبريوكال_هيبريو_HTML_كاليندار_فورماتير": "pyluach.hebrewcal.HebrewHTMLCalendar.formatyear",
    "بيلواتش_هيبريوكال_هيبريو_HTML_كاليندار_فورماتيرنومبير": "pyluach.hebrewcal.HebrewHTMLCalendar.formatyearnumber",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار": "pyluach.hebrewcal.HebrewCalendar",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار_مونثداتيسكاليندار": "pyluach.hebrewcal.HebrewCalendar.monthdatescalendar",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار_يتيرمونثداتيس": "pyluach.hebrewcal.HebrewCalendar.itermonthdates",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار_يتيرمونثديس": "pyluach.hebrewcal.HebrewCalendar.itermonthdays",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار_يتيرمونثديس_2": "pyluach.hebrewcal.HebrewCalendar.itermonthdays2",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار_يتيرمونثديس_3": "pyluach.hebrewcal.HebrewCalendar.itermonthdays3",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار_يتيرمونثديس_4": "pyluach.hebrewcal.HebrewCalendar.itermonthdays4",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار_يتيرويكديس": "pyluach.hebrewcal.HebrewCalendar.iterweekdays",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار_يرداتيسكاليندار": "pyluach.hebrewcal.HebrewCalendar.yeardatescalendar",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار_يرديس_2_كاليندار": "pyluach.hebrewcal.HebrewCalendar.yeardays2calendar",
    "بيلواتش_هيبريوكال_هيبريو_كاليندار_يرديسكاليندار": "pyluach.hebrewcal.HebrewCalendar.yeardayscalendar",
    "بيلواتش_هيبريوكال_هيبريو_نص_كاليندار": "pyluach.hebrewcal.HebrewTextCalendar",
    "بيلواتش_هيبريوكال_هيبريو_نص_كاليندار_فورماتدي": "pyluach.hebrewcal.HebrewTextCalendar.formatday",
    "بيلواتش_هيبريوكال_هيبريو_نص_كاليندار_فورماتمونثنام": "pyluach.hebrewcal.HebrewTextCalendar.formatmonthname",
    "بيلواتش_هيبريوكال_هيبريو_نص_كاليندار_فورماتويكدي": "pyluach.hebrewcal.HebrewTextCalendar.formatweekday",
    "بيلواتش_هيبريوكال_هيبريو_نص_كاليندار_فورماتير": "pyluach.hebrewcal.HebrewTextCalendar.formatyear",
    "بيلواتش_هيبريوكال_يليجال_شهر_خطأ": "pyluach.hebrewcal.IllegalMonthError",
    "بيلواتش_هيبريوكال_يليجال_ويكدي_خطأ": "pyluach.hebrewcal.IllegalWeekdayError",
}

PYLUACH_CONSTS = {
}

IMPORT_MODULES = ['pyluach', 'pyluach.dates', 'pyluach.hebrewcal', 'pyluach.parshios']
IMPORT_CHECK = r"(?<![\w.])(?:pyluach)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLUACH_HELP = [
    "# pyluach - مكتبة pyluach للغة APL",
]

_PYLUACH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyluach_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLUACH_CONSTS:
        return PYLUACH_CONSTS[word]
    if word in PYLUACH_FUNCS:
        return PYLUACH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLUACH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLUACH_TOKEN.sub(_pyluach_replace, text)
