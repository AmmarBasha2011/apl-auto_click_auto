"""مولّد تلقائياً — مكتبة auto_click_auto لـ APL.

مكتبة auto_click_auto للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية auto_click_auto، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTO_CLICK_AUTO_FUNCS = {
    "اوتو_كليك_اوتو_كور_ينابل_كليك_شيل_كومبليتيون": "auto_click_auto.core.enable_click_shell_completion",
    "اوتو_كليك_اوتو_كور_ينابل_كليك_شيل_كومبليتيون_خيار": "auto_click_auto.core.enable_click_shell_completion_option",
    "اوتو_كليك_اوتو_كونستانتس_شيل_نوع": "auto_click_auto.constants.ShellType",
    "اوتو_كليك_اوتو_كونستانتس_شيل_نوع_جلب_كل": "auto_click_auto.constants.ShellType.get_all",
    "اوتو_كليك_اوتو_كونستانتس_شيل_نوع_جلب_كل_قيم": "auto_click_auto.constants.ShellType.get_all_values",
    "اوتو_كليك_اوتو_وتيلس_أضف_شيل_كونفيجوراتيون": "auto_click_auto.utils.add_shell_configuration",
    "اوتو_كليك_اوتو_وتيلس_إنشاء_ملف": "auto_click_auto.utils.create_file",
    "اوتو_كليك_اوتو_وتيلس_احذف_شيل_كونفيجوراتيون": "auto_click_auto.utils.remove_shell_configuration",
    "اوتو_كليك_اوتو_وتيلس_تشيك_سترينجس_ين_ملف": "auto_click_auto.utils.check_strings_in_file",
    "اوتو_كليك_اوتو_وتيلس_ديتيكت_شيل": "auto_click_auto.utils.detect_shell",
    "اوتو_كليك_اوتو_يكسيبتيونس_اوتو_كليك_اوتو_خطأ": "auto_click_auto.exceptions.AutoClickAutoError",
    "اوتو_كليك_اوتو_يكسيبتيونس_شيل_كونفيجوراتيون_ملف_نوت_فاوند_خطأ": "auto_click_auto.exceptions.ShellConfigurationFileNotFoundError",
    "اوتو_كليك_اوتو_يكسيبتيونس_شيل_نوع_نوت_سوبورتيد_خطأ": "auto_click_auto.exceptions.ShellTypeNotSupportedError",
    "اوتو_كليك_اوتو_يكسيبتيونس_شيل_ينف_فار_نوت_فاوند_خطأ": "auto_click_auto.exceptions.ShellEnvVarNotFoundError",
}

AUTO_CLICK_AUTO_CONSTS = {
    "اوتو_كليك_اوتو_كور_TYPE_تشيكينج": "auto_click_auto.core.TYPE_CHECKING",
    "اوتو_كليك_اوتو_كونستانتس_شيل_نوع_BASH": "auto_click_auto.constants.ShellType.BASH",
    "اوتو_كليك_اوتو_كونستانتس_شيل_نوع_FISH": "auto_click_auto.constants.ShellType.FISH",
    "اوتو_كليك_اوتو_كونستانتس_شيل_نوع_ZSH": "auto_click_auto.constants.ShellType.ZSH",
}

IMPORT_MODULES = ['auto_click_auto', 'auto_click_auto.constants', 'auto_click_auto.core', 'auto_click_auto.exceptions', 'auto_click_auto.utils']
IMPORT_CHECK = r"(?<![\w.])(?:auto_click_auto)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTO_CLICK_AUTO_HELP = [
    "# auto_click_auto - مكتبة auto_click_auto للغة APL",
]

_AUTO_CLICK_AUTO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _auto_click_auto_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTO_CLICK_AUTO_CONSTS:
        return AUTO_CLICK_AUTO_CONSTS[word]
    if word in AUTO_CLICK_AUTO_FUNCS:
        return AUTO_CLICK_AUTO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTO_CLICK_AUTO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTO_CLICK_AUTO_TOKEN.sub(_auto_click_auto_replace, text)
