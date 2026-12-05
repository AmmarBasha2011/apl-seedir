# مكتبة seedir للغة APL

مكتبة seedir للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `seedir`.

## التثبيت

```
عمار مكتبة تحميل seedir
```

أو من داخل مشروعك:

```apl
استورد seedir
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `seedir`، فلازم تكون متسطبة:

```
pip install seedir
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 32، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيدير_برينتينج_جلب_ستيليرجس` | `seedir.printing.get_styleargs` | دالة |
| `سيدير_برينتينج_فورمات_يندينت` | `seedir.printing.format_indent` | دالة |
| `سيدير_برينتينج_هل_طابق` | `seedir.printing.is_match` | دالة |
| `سيدير_ريلدير_سيدير` | `seedir.realdir.seedir` | دالة |
| `سيدير_فولديرستروكتور_باثليب_ستروكتور` | `seedir.folderstructure.PathlibStructure` | دالة |
| `سيدير_فولديرستروكتور_باثليب_ستروكتور_جيتنام` | `seedir.folderstructure.PathlibStructure.getname` | دالة |
| `سيدير_فولديرستروكتور_باثليب_ستروكتور_ليستدير` | `seedir.folderstructure.PathlibStructure.listdir` | دالة |
| `سيدير_فولديرستروكتور_باثليب_ستروكتور_يسدير` | `seedir.folderstructure.PathlibStructure.isdir` | دالة |
| `سيدير_فولديرستروكتور_ريل_دير_ستروكتور` | `seedir.folderstructure.RealDirStructure` | دالة |
| `سيدير_فولديرستروكتور_ريل_دير_ستروكتور_جيتنام` | `seedir.folderstructure.RealDirStructure.getname` | دالة |
| `سيدير_فولديرستروكتور_ريل_دير_ستروكتور_ليستدير` | `seedir.folderstructure.RealDirStructure.listdir` | دالة |
| `سيدير_فولديرستروكتور_ريل_دير_ستروكتور_يسدير` | `seedir.folderstructure.RealDirStructure.isdir` | دالة |
| `سيدير_فولديرستروكتور_فاك_دير_ستروكتور` | `seedir.folderstructure.FakeDirStructure` | دالة |
| `سيدير_فولديرستروكتور_فاك_دير_ستروكتور_جيتنام` | `seedir.folderstructure.FakeDirStructure.getname` | دالة |
| `سيدير_فولديرستروكتور_فاك_دير_ستروكتور_ليستدير` | `seedir.folderstructure.FakeDirStructure.listdir` | دالة |
| `سيدير_فولديرستروكتور_فاك_دير_ستروكتور_يسدير` | `seedir.folderstructure.FakeDirStructure.isdir` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور` | `seedir.folderstructure.FolderStructure` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_ابلي_يتيمليميت` | `seedir.folderstructure.FolderStructure.apply_itemlimit` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_ارجس` | `seedir.folderstructure.FolderStructureArgs` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_ارجس_انسخ` | `seedir.folderstructure.FolderStructureArgs.copy` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_ارجس_حدّث_ويث_فورماتير` | `seedir.folderstructure.FolderStructureArgs.update_with_formatter` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_بيوند_ديبث_نص` | `seedir.folderstructure.FolderStructure.beyond_depth_str` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_جلب_أساس_هيدير` | `seedir.folderstructure.FolderStructure.get_base_header` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_جيتنام` | `seedir.folderstructure.FolderStructure.getname` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_رتّب_دير` | `seedir.folderstructure.FolderStructure.sort_dir` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_صفّي_عناصر` | `seedir.folderstructure.FolderStructure.filter_items` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_عدد_فولديرس` | `seedir.folderstructure.FolderStructure.count_folders` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_عدد_فيليس` | `seedir.folderstructure.FolderStructure.count_files` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_ليستدير` | `seedir.folderstructure.FolderStructure.listdir` | دالة |
| `سيدير_فولديرستروكتور_فولدير_ستروكتور_يسدير` | `seedir.folderstructure.FolderStructure.isdir` | دالة |
| `سيدير_فولديرستروكتور_ليستدير_فولباث` | `seedir.folderstructure.listdir_fullpath` | دالة |
| `سيدير_يرورس_فاكيدير_خطأ` | `seedir.errors.FakedirError` | دالة |
