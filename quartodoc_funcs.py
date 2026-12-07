"""مولّد تلقائياً — مكتبة quartodoc لـ APL.

مكتبة quartodoc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية quartodoc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUARTODOC_FUNCS = {
    "كوارتودوك_است_بريفيو": "quartodoc.ast.preview",
    "كوارتودوك_است_ترانسفورم": "quartodoc.ast.transform",
    "كوارتودوك_است_دوكسترينج_سيكتيون_سي_السو": "quartodoc.ast.DocstringSectionSeeAlso",
    "كوارتودوك_است_دوكسترينج_سيكتيون_كيند_باتشيد": "quartodoc.ast.DocstringSectionKindPatched",
    "كوارتودوك_است_دوكسترينج_سيكتيون_نوتيس": "quartodoc.ast.DocstringSectionNotes",
    "كوارتودوك_است_دوكسترينج_سيكتيون_وارنينجس": "quartodoc.ast.DocstringSectionWarnings",
    "كوارتودوك_است_صف_إلى_بيانات": "quartodoc.ast.tuple_to_data",
    "كوارتودوك_است_فورماتير": "quartodoc.ast.Formatter",
    "كوارتودوك_است_فورماتير_جلب_فيلد": "quartodoc.ast.Formatter.get_field",
    "كوارتودوك_است_فورماتير_فمت_بيب": "quartodoc.ast.Formatter.fmt_pipe",
    "كوارتودوك_است_فورماتير_فورمات": "quartodoc.ast.Formatter.format",
    "كوارتودوك_است_يكسامبل_كود": "quartodoc.ast.ExampleCode",
    "كوارتودوك_است_يكسامبل_نص": "quartodoc.ast.ExampleText",
    "كوارتودوك_اوتوسوماري_بارس_فونكتيون": "quartodoc.autosummary.parse_function",
    "كوارتودوك_اوتوسوماري_بويلدير": "quartodoc.autosummary.Builder",
    "كوارتودوك_اوتوسوماري_بويلدير_إنشاء_ينفينتوري": "quartodoc.autosummary.Builder.create_inventory",
    "كوارتودوك_اوتوسوماري_بويلدير_اكتب_دوك_باجيس": "quartodoc.autosummary.Builder.write_doc_pages",
    "كوارتودوك_اوتوسوماري_بويلدير_اكتب_سيديبار": "quartodoc.autosummary.Builder.write_sidebar",
    "كوارتودوك_اوتوسوماري_بويلدير_اكتب_فهرس": "quartodoc.autosummary.Builder.write_index",
    "كوارتودوك_اوتوسوماري_بويلدير_اكتب_كس": "quartodoc.autosummary.Builder.write_css",
    "كوارتودوك_اوتوسوماري_بويلدير_بكجدون": "quartodoc.autosummary.BuilderPkgdown",
    "كوارتودوك_اوتوسوماري_بويلدير_بويلد": "quartodoc.autosummary.Builder.build",
    "كوارتودوك_اوتوسوماري_بويلدير_حمّل_لياوت": "quartodoc.autosummary.Builder.load_layout",
    "كوارتودوك_اوتوسوماري_بويلدير_سينجل_باج": "quartodoc.autosummary.BuilderSinglePage",
    "كوارتودوك_اوتوسوماري_بويلدير_سينجل_باج_اكتب_فهرس": "quartodoc.autosummary.BuilderSinglePage.write_index",
    "كوارتودوك_اوتوسوماري_بويلدير_سينجل_باج_حمّل_لياوت": "quartodoc.autosummary.BuilderSinglePage.load_layout",
    "كوارتودوك_اوتوسوماري_بويلدير_فروم_كوارتو_إعداد": "quartodoc.autosummary.Builder.from_quarto_config",
    "كوارتودوك_اوتوسوماري_جلب_فونكتيون": "quartodoc.autosummary.get_function",
    "كوارتودوك_اوتوسوماري_جلب_وبجيكت": "quartodoc.autosummary.get_object",
    "كوارتودوك_اوتوسوماري_ديناميك_الياس": "quartodoc.autosummary.dynamic_alias",
    "كوارتودوك_اوتوسوماري_ريبلاك_دوكسترينج": "quartodoc.autosummary.replace_docstring",
    "كوارتودوك_بارسيرس_جلب_بارسير_ديفاولتس": "quartodoc.parsers.get_parser_defaults",
    "كوارتودوك_باندوك_بلوكس_اربط_بلوك_كونتينت": "quartodoc.pandoc.blocks.join_block_content",
    "كوارتودوك_باندوك_بلوكس_بارا": "quartodoc.pandoc.blocks.Para",
    "كوارتودوك_باندوك_بلوكس_بلوك": "quartodoc.pandoc.blocks.Block",
    "كوارتودوك_باندوك_بلوكس_بلوكس": "quartodoc.pandoc.blocks.Blocks",
    "كوارتودوك_باندوك_بلوكس_بلوكونتينت_إلى_نص": "quartodoc.pandoc.blocks.blockcontent_to_str",
    "كوارتودوك_باندوك_بلوكس_بلوكونتينت_إلى_نص_عناصر": "quartodoc.pandoc.blocks.blockcontent_to_str_items",
    "كوارتودوك_باندوك_بلوكس_بلين": "quartodoc.pandoc.blocks.Plain",
    "كوارتودوك_باندوك_بلوكس_بوليت_قائمة": "quartodoc.pandoc.blocks.BulletList",
    "كوارتودوك_باندوك_بلوكس_ديف": "quartodoc.pandoc.blocks.Div",
    "كوارتودوك_باندوك_بلوكس_ديفينيتيون_قائمة": "quartodoc.pandoc.blocks.DefinitionList",
    "كوارتودوك_باندوك_بلوكس_كود_بلوك": "quartodoc.pandoc.blocks.CodeBlock",
    "كوارتودوك_باندوك_بلوكس_هيدير": "quartodoc.pandoc.blocks.Header",
    "كوارتودوك_باندوك_بلوكس_ورديريد_قائمة": "quartodoc.pandoc.blocks.OrderedList",
    "كوارتودوك_باندوك_كومبونينتس_اتر": "quartodoc.pandoc.components.Attr",
    "كوارتودوك_باندوك_ينلينيس_اربط_ينلين_كونتينت": "quartodoc.pandoc.inlines.join_inline_content",
    "كوارتودوك_باندوك_ينلينيس_سبان": "quartodoc.pandoc.inlines.Span",
    "كوارتودوك_باندوك_ينلينيس_سترونج": "quartodoc.pandoc.inlines.Strong",
    "كوارتودوك_باندوك_ينلينيس_كود": "quartodoc.pandoc.inlines.Code",
    "كوارتودوك_باندوك_ينلينيس_لينك": "quartodoc.pandoc.inlines.Link",
    "كوارتودوك_باندوك_ينلينيس_نص": "quartodoc.pandoc.inlines.Str",
    "كوارتودوك_باندوك_ينلينيس_نص_اس_قائمة_عنصر": "quartodoc.pandoc.inlines.str_as_list_item",
    "كوارتودوك_باندوك_ينلينيس_يماج": "quartodoc.pandoc.inlines.Image",
    "كوارتودوك_باندوك_ينلينيس_يمف": "quartodoc.pandoc.inlines.Emph",
    "كوارتودوك_باندوك_ينلينيس_ينلين": "quartodoc.pandoc.inlines.Inline",
    "كوارتودوك_باندوك_ينلينيس_ينلينيس": "quartodoc.pandoc.inlines.Inlines",
    "كوارتودوك_باندوك_ينلينيس_ينلينيكونتينت_إلى_نص": "quartodoc.pandoc.inlines.inlinecontent_to_str",
    "كوارتودوك_بويلدير_بلويبرينت_بلويبرينت": "quartodoc.builder.blueprint.blueprint",
    "كوارتودوك_بويلدير_بلويبرينت_بلويبرينت_ترانسفورمير": "quartodoc.builder.blueprint.BlueprintTransformer",
    "كوارتودوك_بويلدير_بلويبرينت_بلويبرينت_ترانسفورمير_جلب_وبجيكت_ثابت": "quartodoc.builder.blueprint.BlueprintTransformer.get_object_fixed",
    "كوارتودوك_بويلدير_بلويبرينت_بلويبرينت_ترانسفورمير_فيسيت": "quartodoc.builder.blueprint.BlueprintTransformer.visit",
    "كوارتودوك_بويلدير_بلويبرينت_بلويبرينت_ترانسفورمير_يكسيت": "quartodoc.builder.blueprint.BlueprintTransformer.exit",
    "كوارتودوك_بويلدير_بلويبرينت_بلويبرينت_ترانسفورمير_ينتير": "quartodoc.builder.blueprint.BlueprintTransformer.enter",
    "كوارتودوك_بويلدير_بلويبرينت_ستريب_باكاج_اسم": "quartodoc.builder.blueprint.strip_package_name",
    "كوارتودوك_بويلدير_كوليكت_كوليكت": "quartodoc.builder.collect.collect",
    "كوارتودوك_بويلدير_كوليكت_كوليكت_ترانسفورمير": "quartodoc.builder.collect.CollectTransformer",
    "كوارتودوك_بويلدير_كوليكت_كوليكت_ترانسفورمير_جد_باج_نود": "quartodoc.builder.collect.CollectTransformer.find_page_node",
    "كوارتودوك_بويلدير_كوليكت_كوليكت_ترانسفورمير_يكسيت": "quartodoc.builder.collect.CollectTransformer.exit",
    "كوارتودوك_بويلدير_وتيلس_بيدانتيك_ترانسفورمير": "quartodoc.builder.utils.PydanticTransformer",
    "كوارتودوك_بويلدير_وتيلس_بيدانتيك_ترانسفورمير_فيسيت": "quartodoc.builder.utils.PydanticTransformer.visit",
    "كوارتودوك_بويلدير_وتيلس_بيدانتيك_ترانسفورمير_يكسيت": "quartodoc.builder.utils.PydanticTransformer.exit",
    "كوارتودوك_بويلدير_وتيلس_بيدانتيك_ترانسفورمير_ينتير": "quartodoc.builder.utils.PydanticTransformer.enter",
    "كوارتودوك_بويلدير_وتيلس_وركاراوند_مفتاح_خطأ": "quartodoc.builder.utils.WorkaroundKeyError",
    "كوارتودوك_رينديريرس_أساس_رينديرير": "quartodoc.renderers.base.Renderer",
    "كوارتودوك_رينديريرس_أساس_رينديرير_ريندير": "quartodoc.renderers.base.Renderer.render",
    "كوارتودوك_رينديريرس_أساس_رينديرير_فروم_إعداد": "quartodoc.renderers.base.Renderer.from_config",
    "كوارتودوك_رينديريرس_أساس_سانيتيز": "quartodoc.renderers.base.sanitize",
    "كوارتودوك_رينديريرس_أساس_كونفيرت_رست_لينك_إلى_مد": "quartodoc.renderers.base.convert_rst_link_to_md",
    "كوارتودوك_رينديريرس_أساس_يسكاب": "quartodoc.renderers.base.escape",
    "كوارتودوك_رينديريرس_مد_رينديرير_بارام_رو": "quartodoc.renderers.md_renderer.ParamRow",
    "كوارتودوك_رينديريرس_مد_رينديرير_بارام_رو_إلى_ديفينيتيون_قائمة": "quartodoc.renderers.md_renderer.ParamRow.to_definition_list",
    "كوارتودوك_رينديريرس_مد_رينديرير_بارام_رو_إلى_صف": "quartodoc.renderers.md_renderer.ParamRow.to_tuple",
    "كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير": "quartodoc.renderers.md_renderer.MdRenderer",
    "كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير_ريندير": "quartodoc.renderers.md_renderer.MdRenderer.render",
    "كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير_ريندير_انوتاتيون": "quartodoc.renderers.md_renderer.MdRenderer.render_annotation",
    "كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير_ريندير_هيدير": "quartodoc.renderers.md_renderer.MdRenderer.render_header",
    "كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير_سوماريز": "quartodoc.renderers.md_renderer.MdRenderer.summarize",
    "كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير_سيجناتور": "quartodoc.renderers.md_renderer.MdRenderer.signature",
    "كوارتودوك_فاليداتيون_فمت": "quartodoc.validation.fmt",
    "كوارتودوك_فاليداتيون_فمت_كل": "quartodoc.validation.fmt_all",
    "كوارتودوك_لياوت_اوتو": "quartodoc.layout.Auto",
    "كوارتودوك_لياوت_اوتو_خيارات": "quartodoc.layout.AutoOptions",
    "كوارتودوك_لياوت_باج": "quartodoc.layout.Page",
    "كوارتودوك_لياوت_تشويسيس_تشيلدرين": "quartodoc.layout.ChoicesChildren",
    "كوارتودوك_لياوت_دوك": "quartodoc.layout.Doc",
    "كوارتودوك_لياوت_دوك_اتريبوت": "quartodoc.layout.DocAttribute",
    "كوارتودوك_لياوت_دوك_فروم_جريف": "quartodoc.layout.Doc.from_griffe",
    "كوارتودوك_لياوت_دوك_فونكتيون": "quartodoc.layout.DocFunction",
    "كوارتودوك_لياوت_دوك_كلاس": "quartodoc.layout.DocClass",
    "كوارتودوك_لياوت_دوك_مودول": "quartodoc.layout.DocModule",
    "كوارتودوك_لياوت_سوماري_ديتيلس": "quartodoc.layout.SummaryDetails",
    "كوارتودوك_لياوت_سيكتيون": "quartodoc.layout.Section",
    "كوارتودوك_لياوت_عنصر": "quartodoc.layout.Item",
    "كوارتودوك_لياوت_لياوت": "quartodoc.layout.Layout",
    "كوارتودوك_لياوت_لينك": "quartodoc.layout.Link",
    "كوارتودوك_لياوت_ميسينج": "quartodoc.layout.MISSING",
    "كوارتودوك_لياوت_ميمبير_باج": "quartodoc.layout.MemberPage",
    "كوارتودوك_لياوت_نص": "quartodoc.layout.Text",
    "كوارتودوك_لياوت_ينتيرلاسيد": "quartodoc.layout.Interlaced",
    "كوارتودوك_ينتيرلينكس_بارس_رست_ستيل_ريف": "quartodoc.interlinks.parse_rst_style_ref",
    "كوارتودوك_ينتيرلينكس_بارس_مد_ستيل_لينك": "quartodoc.interlinks.parse_md_style_link",
    "كوارتودوك_ينتيرلينكس_تيست_سبيك": "quartodoc.interlinks.TestSpec",
    "كوارتودوك_ينتيرلينكس_تيست_سبيك_ينتري": "quartodoc.interlinks.TestSpecEntry",
    "كوارتودوك_ينتيرلينكس_جلب_مسار_إلى_روت": "quartodoc.interlinks.get_path_to_root",
    "كوارتودوك_ينتيرلينكس_ريف": "quartodoc.interlinks.Ref",
    "كوارتودوك_ينتيرلينكس_ريف_سينتاكس_خطأ": "quartodoc.interlinks.RefSyntaxError",
    "كوارتودوك_ينتيرلينكس_ريف_فروم_نص": "quartodoc.interlinks.Ref.from_string",
    "كوارتودوك_ينتيرلينكس_كود": "quartodoc.interlinks.Code",
    "كوارتودوك_ينتيرلينكس_لينك": "quartodoc.interlinks.Link",
    "كوارتودوك_ينتيرلينكس_ونتشانجيد": "quartodoc.interlinks.Unchanged",
    "كوارتودوك_ينتيرلينكس_ينف_لوكوب_خطأ": "quartodoc.interlinks.InvLookupError",
    "كوارتودوك_ينتيرلينكس_ينفينتوري_فروم_ورل": "quartodoc.interlinks.inventory_from_url",
    "كوارتودوك_ينتيرلينكس_ينفينتوريس": "quartodoc.interlinks.Inventories",
    "كوارتودوك_ينتيرلينكس_ينفينتوريس_باندوك_ريف_إلى_انتشور": "quartodoc.interlinks.Inventories.pandoc_ref_to_anchor",
    "كوارتودوك_ينتيرلينكس_ينفينتوريس_حمّل_ينفينتوري": "quartodoc.interlinks.Inventories.load_inventory",
    "كوارتودوك_ينتيرلينكس_ينفينتوريس_ريف_إلى_انتشور": "quartodoc.interlinks.Inventories.ref_to_anchor",
    "كوارتودوك_ينتيرلينكس_ينفينتوريس_عناصر": "quartodoc.interlinks.Inventories.items",
    "كوارتودوك_ينتيرلينكس_ينفينتوريس_فروم_عناصر": "quartodoc.interlinks.Inventories.from_items",
    "كوارتودوك_ينتيرلينكس_ينفينتوريس_فروم_كوارتو_إعداد": "quartodoc.interlinks.Inventories.from_quarto_config",
    "كوارتودوك_ينتيرلينكس_ينفينتوريس_لوكوب_ريفيرينك": "quartodoc.interlinks.Inventories.lookup_reference",
    "كوارتودوك_ينتيرلينكس_ينفينتوريس_نورماليز_رول": "quartodoc.interlinks.Inventories.normalize_role",
    "كوارتودوك_ينتيرلينكس_ينهانسيد_عنصر": "quartodoc.interlinks.EnhancedItem",
    "كوارتودوك_ينتيرلينكس_ينهانسيد_عنصر_ماك_سيمبل": "quartodoc.interlinks.EnhancedItem.make_simple",
    "كوارتودوك_ينفينتوري_إنشاء_ينفينتوري": "quartodoc.inventory.create_inventory",
    "كوارتودوك_ينفينتوري_كونفيرت_ينفينتوري": "quartodoc.inventory.convert_inventory",
}

QUARTODOC_CONSTS = {
    "كوارتودوك_باندوك_بلوكس_SEP": "quartodoc.pandoc.blocks.SEP",
    "كوارتودوك_باندوك_بلوكس_يندينت": "quartodoc.pandoc.blocks.INDENT",
    "كوارتودوك_باندوك_ينلينيس_SEP": "quartodoc.pandoc.inlines.SEP",
    "كوارتودوك_بويلدير_بلويبرينت_TYPE_تشيكينج": "quartodoc.builder.blueprint.TYPE_CHECKING",
    "كوارتودوك_بويلدير_وتيلس_بيدانتيك_ترانسفورمير_LOG": "quartodoc.builder.utils.PydanticTransformer.LOG",
    "كوارتودوك_ينتيرلينكس_ENV_بروجيكت_ROOT": "quartodoc.interlinks.ENV_PROJECT_ROOT",
}

IMPORT_MODULES = ['quartodoc', 'quartodoc.ast', 'quartodoc.autosummary', 'quartodoc.builder.blueprint', 'quartodoc.builder.collect', 'quartodoc.builder.utils', 'quartodoc.interlinks', 'quartodoc.inventory', 'quartodoc.layout', 'quartodoc.pandoc.blocks', 'quartodoc.pandoc.components', 'quartodoc.pandoc.inlines', 'quartodoc.parsers', 'quartodoc.renderers.base', 'quartodoc.renderers.md_renderer', 'quartodoc.validation']
IMPORT_CHECK = r"(?<![\w.])(?:quartodoc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUARTODOC_HELP = [
    "# quartodoc - مكتبة quartodoc للغة APL",
]

_QUARTODOC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _quartodoc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUARTODOC_CONSTS:
        return QUARTODOC_CONSTS[word]
    if word in QUARTODOC_FUNCS:
        return QUARTODOC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUARTODOC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUARTODOC_TOKEN.sub(_quartodoc_replace, text)
