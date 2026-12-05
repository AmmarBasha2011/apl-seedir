"""مولّد تلقائياً — مكتبة seedir لـ APL.

مكتبة seedir للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية seedir، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEEDIR_FUNCS = {
    "سيدير_برينتينج_جلب_ستيليرجس": "seedir.printing.get_styleargs",
    "سيدير_برينتينج_فورمات_يندينت": "seedir.printing.format_indent",
    "سيدير_برينتينج_هل_طابق": "seedir.printing.is_match",
    "سيدير_ريلدير_سيدير": "seedir.realdir.seedir",
    "سيدير_فولديرستروكتور_باثليب_ستروكتور": "seedir.folderstructure.PathlibStructure",
    "سيدير_فولديرستروكتور_باثليب_ستروكتور_جيتنام": "seedir.folderstructure.PathlibStructure.getname",
    "سيدير_فولديرستروكتور_باثليب_ستروكتور_ليستدير": "seedir.folderstructure.PathlibStructure.listdir",
    "سيدير_فولديرستروكتور_باثليب_ستروكتور_يسدير": "seedir.folderstructure.PathlibStructure.isdir",
    "سيدير_فولديرستروكتور_ريل_دير_ستروكتور": "seedir.folderstructure.RealDirStructure",
    "سيدير_فولديرستروكتور_ريل_دير_ستروكتور_جيتنام": "seedir.folderstructure.RealDirStructure.getname",
    "سيدير_فولديرستروكتور_ريل_دير_ستروكتور_ليستدير": "seedir.folderstructure.RealDirStructure.listdir",
    "سيدير_فولديرستروكتور_ريل_دير_ستروكتور_يسدير": "seedir.folderstructure.RealDirStructure.isdir",
    "سيدير_فولديرستروكتور_فاك_دير_ستروكتور": "seedir.folderstructure.FakeDirStructure",
    "سيدير_فولديرستروكتور_فاك_دير_ستروكتور_جيتنام": "seedir.folderstructure.FakeDirStructure.getname",
    "سيدير_فولديرستروكتور_فاك_دير_ستروكتور_ليستدير": "seedir.folderstructure.FakeDirStructure.listdir",
    "سيدير_فولديرستروكتور_فاك_دير_ستروكتور_يسدير": "seedir.folderstructure.FakeDirStructure.isdir",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور": "seedir.folderstructure.FolderStructure",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_ابلي_يتيمليميت": "seedir.folderstructure.FolderStructure.apply_itemlimit",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_ارجس": "seedir.folderstructure.FolderStructureArgs",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_ارجس_انسخ": "seedir.folderstructure.FolderStructureArgs.copy",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_ارجس_حدّث_ويث_فورماتير": "seedir.folderstructure.FolderStructureArgs.update_with_formatter",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_بيوند_ديبث_نص": "seedir.folderstructure.FolderStructure.beyond_depth_str",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_جلب_أساس_هيدير": "seedir.folderstructure.FolderStructure.get_base_header",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_جيتنام": "seedir.folderstructure.FolderStructure.getname",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_رتّب_دير": "seedir.folderstructure.FolderStructure.sort_dir",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_صفّي_عناصر": "seedir.folderstructure.FolderStructure.filter_items",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_عدد_فولديرس": "seedir.folderstructure.FolderStructure.count_folders",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_عدد_فيليس": "seedir.folderstructure.FolderStructure.count_files",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_ليستدير": "seedir.folderstructure.FolderStructure.listdir",
    "سيدير_فولديرستروكتور_فولدير_ستروكتور_يسدير": "seedir.folderstructure.FolderStructure.isdir",
    "سيدير_فولديرستروكتور_ليستدير_فولباث": "seedir.folderstructure.listdir_fullpath",
    "سيدير_يرورس_فاكيدير_خطأ": "seedir.errors.FakedirError",
}

SEEDIR_CONSTS = {
}

IMPORT_MODULES = ['seedir', 'seedir.errors', 'seedir.fakedir', 'seedir.folderstructure', 'seedir.printing', 'seedir.realdir']
IMPORT_CHECK = r"(?<![\w.])(?:seedir)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEEDIR_HELP = [
    "# seedir - مكتبة seedir للغة APL",
]

_SEEDIR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _seedir_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEEDIR_CONSTS:
        return SEEDIR_CONSTS[word]
    if word in SEEDIR_FUNCS:
        return SEEDIR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEEDIR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEEDIR_TOKEN.sub(_seedir_replace, text)
