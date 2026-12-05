"""مولّد تلقائياً — مكتبة sortedcollections لـ APL.

مكتبة sortedcollections للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sortedcollections، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SORTEDCOLLECTIONS_FUNCS = {
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة": "sortedcollections.recipes.SegmentList",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_أدرج": "sortedcollections.recipes.SegmentList.insert",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_أضف": "sortedcollections.recipes.SegmentList.add",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_ألحق": "sortedcollections.recipes.SegmentList.append",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_اعكس": "sortedcollections.recipes.SegmentList.reverse",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_تنصيف": "sortedcollections.recipes.SegmentList.bisect",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_تنصيف_مفتاح": "sortedcollections.recipes.SegmentList.bisect_key",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_تنصيف_مفتاح_يسار": "sortedcollections.recipes.SegmentList.bisect_key_left",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_تنصيف_مفتاح_يمين": "sortedcollections.recipes.SegmentList.bisect_key_right",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_تنصيف_يسار": "sortedcollections.recipes.SegmentList.bisect_left",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_تنصيف_يمين": "sortedcollections.recipes.SegmentList.bisect_right",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_حدّث": "sortedcollections.recipes.SegmentList.update",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_رتّب": "sortedcollections.recipes.SegmentList.sort",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_زيرو": "sortedcollections.recipes.SegmentList.zero",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_مدى_فهرسي": "sortedcollections.recipes.SegmentList.irange",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_مدى_فهرسي_مفتاح": "sortedcollections.recipes.SegmentList.irange_key",
    "سورتيدكوليكتيونس_ريسيبيس_سيجمينت_قائمة_مدّد": "sortedcollections.recipes.SegmentList.extend",
    "سورتيدكوليكتيونس_ريسيبيس_عنصر_مرتب_قاموس": "sortedcollections.recipes.ItemSortedDict",
    "سورتيدكوليكتيونس_ريسيبيس_عنصر_مرتب_قاموس_انسخ": "sortedcollections.recipes.ItemSortedDict.copy",
    "سورتيدكوليكتيونس_ريسيبيس_قيمة_مرتب_قاموس": "sortedcollections.recipes.ValueSortedDict",
    "سورتيدكوليكتيونس_ريسيبيس_قيمة_مرتب_قاموس_انسخ": "sortedcollections.recipes.ValueSortedDict.copy",
    "سورتيدكوليكتيونس_ريسيبيس_ورديريد_ضبط": "sortedcollections.recipes.OrderedSet",
    "سورتيدكوليكتيونس_ريسيبيس_ورديريد_ضبط_أضف": "sortedcollections.recipes.OrderedSet.add",
    "سورتيدكوليكتيونس_ريسيبيس_ورديريد_ضبط_تجاهل": "sortedcollections.recipes.OrderedSet.discard",
    "سورتيدكوليكتيونس_ريسيبيس_ورديريد_ضبط_عدد": "sortedcollections.recipes.OrderedSet.count",
    "سورتيدكوليكتيونس_ريسيبيس_ورديريد_ضبط_فهرس": "sortedcollections.recipes.OrderedSet.index",
    "سورتيدكوليكتيونس_ريسيبيس_ينديكسابل_ضبط": "sortedcollections.recipes.IndexableSet",
    "سورتيدكوليكتيونس_ريسيبيس_ينديكسابل_قاموس": "sortedcollections.recipes.IndexableDict",
    "سورتيدكوليكتيونس_نيريستديكت_نيريست_قاموس": "sortedcollections.nearestdict.NearestDict",
    "سورتيدكوليكتيونس_نيريستديكت_نيريست_قاموس_نيريست_مفتاح": "sortedcollections.nearestdict.NearestDict.nearest_key",
    "سورتيدكوليكتيونس_ورديريديكت_عناصر_عرض": "sortedcollections.ordereddict.ItemsView",
    "سورتيدكوليكتيونس_ورديريديكت_قيم_عرض": "sortedcollections.ordereddict.ValuesView",
    "سورتيدكوليكتيونس_ورديريديكت_مفاتيح_عرض": "sortedcollections.ordereddict.KeysView",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس": "sortedcollections.ordereddict.OrderedDict",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس_اسحب": "sortedcollections.ordereddict.OrderedDict.pop",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس_اسحب_عنصراً": "sortedcollections.ordereddict.OrderedDict.popitem",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس_امسح": "sortedcollections.ordereddict.OrderedDict.clear",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس_انسخ": "sortedcollections.ordereddict.OrderedDict.copy",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس_حدّث": "sortedcollections.ordereddict.OrderedDict.update",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس_ضبط_افتراضي": "sortedcollections.ordereddict.OrderedDict.setdefault",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس_عناصر": "sortedcollections.ordereddict.OrderedDict.items",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس_فرومكيس": "sortedcollections.ordereddict.OrderedDict.fromkeys",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس_قيم": "sortedcollections.ordereddict.OrderedDict.values",
    "سورتيدكوليكتيونس_ورديريديكت_ورديريد_قاموس_مفاتيح": "sortedcollections.ordereddict.OrderedDict.keys",
}

SORTEDCOLLECTIONS_CONSTS = {
    "سورتيدكوليكتيونس_نيريستديكت_نيريست_قاموس_نيريست": "sortedcollections.nearestdict.NearestDict.NEAREST",
    "سورتيدكوليكتيونس_نيريستديكت_نيريست_قاموس_نيريست_NEXT": "sortedcollections.nearestdict.NearestDict.NEAREST_NEXT",
    "سورتيدكوليكتيونس_نيريستديكت_نيريست_قاموس_نيريست_PREV": "sortedcollections.nearestdict.NearestDict.NEAREST_PREV",
}

IMPORT_MODULES = ['sortedcollections', 'sortedcollections.nearestdict', 'sortedcollections.ordereddict', 'sortedcollections.recipes']
IMPORT_CHECK = r"(?<![\w.])(?:sortedcollections)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SORTEDCOLLECTIONS_HELP = [
    "# sortedcollections - مكتبة sortedcollections للغة APL",
]

_SORTEDCOLLECTIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sortedcollections_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SORTEDCOLLECTIONS_CONSTS:
        return SORTEDCOLLECTIONS_CONSTS[word]
    if word in SORTEDCOLLECTIONS_FUNCS:
        return SORTEDCOLLECTIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SORTEDCOLLECTIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SORTEDCOLLECTIONS_TOKEN.sub(_sortedcollections_replace, text)
