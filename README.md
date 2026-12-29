Last updated: 2026-12-07

# مكتبة quartodoc للغة APL

مكتبة quartodoc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `quartodoc`.

## التثبيت

```
عمار مكتبة تحميل quartodoc
```

أو من داخل مشروعك:

```apl
استورد quartodoc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `quartodoc`، فلازم تكون متسطبة:

```
pip install quartodoc
```

## الكلمات اللي بتضيفها

**142 عنصراً عربياً** (الدوال: 136، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوارتودوك_است_بريفيو` | `quartodoc.ast.preview` | دالة |
| `كوارتودوك_است_ترانسفورم` | `quartodoc.ast.transform` | دالة |
| `كوارتودوك_است_دوكسترينج_سيكتيون_سي_السو` | `quartodoc.ast.DocstringSectionSeeAlso` | دالة |
| `كوارتودوك_است_دوكسترينج_سيكتيون_كيند_باتشيد` | `quartodoc.ast.DocstringSectionKindPatched` | دالة |
| `كوارتودوك_است_دوكسترينج_سيكتيون_نوتيس` | `quartodoc.ast.DocstringSectionNotes` | دالة |
| `كوارتودوك_است_دوكسترينج_سيكتيون_وارنينجس` | `quartodoc.ast.DocstringSectionWarnings` | دالة |
| `كوارتودوك_است_صف_إلى_بيانات` | `quartodoc.ast.tuple_to_data` | دالة |
| `كوارتودوك_است_فورماتير` | `quartodoc.ast.Formatter` | دالة |
| `كوارتودوك_است_فورماتير_جلب_فيلد` | `quartodoc.ast.Formatter.get_field` | دالة |
| `كوارتودوك_است_فورماتير_فمت_بيب` | `quartodoc.ast.Formatter.fmt_pipe` | دالة |
| `كوارتودوك_است_فورماتير_فورمات` | `quartodoc.ast.Formatter.format` | دالة |
| `كوارتودوك_است_يكسامبل_كود` | `quartodoc.ast.ExampleCode` | دالة |
| `كوارتودوك_است_يكسامبل_نص` | `quartodoc.ast.ExampleText` | دالة |
| `كوارتودوك_اوتوسوماري_بارس_فونكتيون` | `quartodoc.autosummary.parse_function` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير` | `quartodoc.autosummary.Builder` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_إنشاء_ينفينتوري` | `quartodoc.autosummary.Builder.create_inventory` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_اكتب_دوك_باجيس` | `quartodoc.autosummary.Builder.write_doc_pages` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_اكتب_سيديبار` | `quartodoc.autosummary.Builder.write_sidebar` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_اكتب_فهرس` | `quartodoc.autosummary.Builder.write_index` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_اكتب_كس` | `quartodoc.autosummary.Builder.write_css` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_بكجدون` | `quartodoc.autosummary.BuilderPkgdown` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_بويلد` | `quartodoc.autosummary.Builder.build` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_حمّل_لياوت` | `quartodoc.autosummary.Builder.load_layout` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_سينجل_باج` | `quartodoc.autosummary.BuilderSinglePage` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_سينجل_باج_اكتب_فهرس` | `quartodoc.autosummary.BuilderSinglePage.write_index` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_سينجل_باج_حمّل_لياوت` | `quartodoc.autosummary.BuilderSinglePage.load_layout` | دالة |
| `كوارتودوك_اوتوسوماري_بويلدير_فروم_كوارتو_إعداد` | `quartodoc.autosummary.Builder.from_quarto_config` | دالة |
| `كوارتودوك_اوتوسوماري_جلب_فونكتيون` | `quartodoc.autosummary.get_function` | دالة |
| `كوارتودوك_اوتوسوماري_جلب_وبجيكت` | `quartodoc.autosummary.get_object` | دالة |
| `كوارتودوك_اوتوسوماري_ديناميك_الياس` | `quartodoc.autosummary.dynamic_alias` | دالة |
| `كوارتودوك_اوتوسوماري_ريبلاك_دوكسترينج` | `quartodoc.autosummary.replace_docstring` | دالة |
| `كوارتودوك_بارسيرس_جلب_بارسير_ديفاولتس` | `quartodoc.parsers.get_parser_defaults` | دالة |
| `كوارتودوك_باندوك_بلوكس_اربط_بلوك_كونتينت` | `quartodoc.pandoc.blocks.join_block_content` | دالة |
| `كوارتودوك_باندوك_بلوكس_بارا` | `quartodoc.pandoc.blocks.Para` | دالة |
| `كوارتودوك_باندوك_بلوكس_بلوك` | `quartodoc.pandoc.blocks.Block` | دالة |
| `كوارتودوك_باندوك_بلوكس_بلوكس` | `quartodoc.pandoc.blocks.Blocks` | دالة |
| `كوارتودوك_باندوك_بلوكس_بلوكونتينت_إلى_نص` | `quartodoc.pandoc.blocks.blockcontent_to_str` | دالة |
| `كوارتودوك_باندوك_بلوكس_بلوكونتينت_إلى_نص_عناصر` | `quartodoc.pandoc.blocks.blockcontent_to_str_items` | دالة |
| `كوارتودوك_باندوك_بلوكس_بلين` | `quartodoc.pandoc.blocks.Plain` | دالة |
| `كوارتودوك_باندوك_بلوكس_بوليت_قائمة` | `quartodoc.pandoc.blocks.BulletList` | دالة |
| `كوارتودوك_باندوك_بلوكس_ديف` | `quartodoc.pandoc.blocks.Div` | دالة |
| `كوارتودوك_باندوك_بلوكس_ديفينيتيون_قائمة` | `quartodoc.pandoc.blocks.DefinitionList` | دالة |
| `كوارتودوك_باندوك_بلوكس_كود_بلوك` | `quartodoc.pandoc.blocks.CodeBlock` | دالة |
| `كوارتودوك_باندوك_بلوكس_هيدير` | `quartodoc.pandoc.blocks.Header` | دالة |
| `كوارتودوك_باندوك_بلوكس_ورديريد_قائمة` | `quartodoc.pandoc.blocks.OrderedList` | دالة |
| `كوارتودوك_باندوك_كومبونينتس_اتر` | `quartodoc.pandoc.components.Attr` | دالة |
| `كوارتودوك_باندوك_ينلينيس_اربط_ينلين_كونتينت` | `quartodoc.pandoc.inlines.join_inline_content` | دالة |
| `كوارتودوك_باندوك_ينلينيس_سبان` | `quartodoc.pandoc.inlines.Span` | دالة |
| `كوارتودوك_باندوك_ينلينيس_سترونج` | `quartodoc.pandoc.inlines.Strong` | دالة |
| `كوارتودوك_باندوك_ينلينيس_كود` | `quartodoc.pandoc.inlines.Code` | دالة |
| `كوارتودوك_باندوك_ينلينيس_لينك` | `quartodoc.pandoc.inlines.Link` | دالة |
| `كوارتودوك_باندوك_ينلينيس_نص` | `quartodoc.pandoc.inlines.Str` | دالة |
| `كوارتودوك_باندوك_ينلينيس_نص_اس_قائمة_عنصر` | `quartodoc.pandoc.inlines.str_as_list_item` | دالة |
| `كوارتودوك_باندوك_ينلينيس_يماج` | `quartodoc.pandoc.inlines.Image` | دالة |
| `كوارتودوك_باندوك_ينلينيس_يمف` | `quartodoc.pandoc.inlines.Emph` | دالة |
| `كوارتودوك_باندوك_ينلينيس_ينلين` | `quartodoc.pandoc.inlines.Inline` | دالة |
| `كوارتودوك_باندوك_ينلينيس_ينلينيس` | `quartodoc.pandoc.inlines.Inlines` | دالة |
| `كوارتودوك_باندوك_ينلينيس_ينلينيكونتينت_إلى_نص` | `quartodoc.pandoc.inlines.inlinecontent_to_str` | دالة |
| `كوارتودوك_بويلدير_بلويبرينت_بلويبرينت` | `quartodoc.builder.blueprint.blueprint` | دالة |
| `كوارتودوك_بويلدير_بلويبرينت_بلويبرينت_ترانسفورمير` | `quartodoc.builder.blueprint.BlueprintTransformer` | دالة |
| `كوارتودوك_بويلدير_بلويبرينت_بلويبرينت_ترانسفورمير_جلب_وبجيكت_ثابت` | `quartodoc.builder.blueprint.BlueprintTransformer.get_object_fixed` | دالة |
| `كوارتودوك_بويلدير_بلويبرينت_بلويبرينت_ترانسفورمير_فيسيت` | `quartodoc.builder.blueprint.BlueprintTransformer.visit` | دالة |
| `كوارتودوك_بويلدير_بلويبرينت_بلويبرينت_ترانسفورمير_يكسيت` | `quartodoc.builder.blueprint.BlueprintTransformer.exit` | دالة |
| `كوارتودوك_بويلدير_بلويبرينت_بلويبرينت_ترانسفورمير_ينتير` | `quartodoc.builder.blueprint.BlueprintTransformer.enter` | دالة |
| `كوارتودوك_بويلدير_بلويبرينت_ستريب_باكاج_اسم` | `quartodoc.builder.blueprint.strip_package_name` | دالة |
| `كوارتودوك_بويلدير_كوليكت_كوليكت` | `quartodoc.builder.collect.collect` | دالة |
| `كوارتودوك_بويلدير_كوليكت_كوليكت_ترانسفورمير` | `quartodoc.builder.collect.CollectTransformer` | دالة |
| `كوارتودوك_بويلدير_كوليكت_كوليكت_ترانسفورمير_جد_باج_نود` | `quartodoc.builder.collect.CollectTransformer.find_page_node` | دالة |
| `كوارتودوك_بويلدير_كوليكت_كوليكت_ترانسفورمير_يكسيت` | `quartodoc.builder.collect.CollectTransformer.exit` | دالة |
| `كوارتودوك_بويلدير_وتيلس_بيدانتيك_ترانسفورمير` | `quartodoc.builder.utils.PydanticTransformer` | دالة |
| `كوارتودوك_بويلدير_وتيلس_بيدانتيك_ترانسفورمير_فيسيت` | `quartodoc.builder.utils.PydanticTransformer.visit` | دالة |
| `كوارتودوك_بويلدير_وتيلس_بيدانتيك_ترانسفورمير_يكسيت` | `quartodoc.builder.utils.PydanticTransformer.exit` | دالة |
| `كوارتودوك_بويلدير_وتيلس_بيدانتيك_ترانسفورمير_ينتير` | `quartodoc.builder.utils.PydanticTransformer.enter` | دالة |
| `كوارتودوك_بويلدير_وتيلس_وركاراوند_مفتاح_خطأ` | `quartodoc.builder.utils.WorkaroundKeyError` | دالة |
| `كوارتودوك_رينديريرس_أساس_رينديرير` | `quartodoc.renderers.base.Renderer` | دالة |
| `كوارتودوك_رينديريرس_أساس_رينديرير_ريندير` | `quartodoc.renderers.base.Renderer.render` | دالة |
| `كوارتودوك_رينديريرس_أساس_رينديرير_فروم_إعداد` | `quartodoc.renderers.base.Renderer.from_config` | دالة |
| `كوارتودوك_رينديريرس_أساس_سانيتيز` | `quartodoc.renderers.base.sanitize` | دالة |
| `كوارتودوك_رينديريرس_أساس_كونفيرت_رست_لينك_إلى_مد` | `quartodoc.renderers.base.convert_rst_link_to_md` | دالة |
| `كوارتودوك_رينديريرس_أساس_يسكاب` | `quartodoc.renderers.base.escape` | دالة |
| `كوارتودوك_رينديريرس_مد_رينديرير_بارام_رو` | `quartodoc.renderers.md_renderer.ParamRow` | دالة |
| `كوارتودوك_رينديريرس_مد_رينديرير_بارام_رو_إلى_ديفينيتيون_قائمة` | `quartodoc.renderers.md_renderer.ParamRow.to_definition_list` | دالة |
| `كوارتودوك_رينديريرس_مد_رينديرير_بارام_رو_إلى_صف` | `quartodoc.renderers.md_renderer.ParamRow.to_tuple` | دالة |
| `كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير` | `quartodoc.renderers.md_renderer.MdRenderer` | دالة |
| `كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير_ريندير` | `quartodoc.renderers.md_renderer.MdRenderer.render` | دالة |
| `كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير_ريندير_انوتاتيون` | `quartodoc.renderers.md_renderer.MdRenderer.render_annotation` | دالة |
| `كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير_ريندير_هيدير` | `quartodoc.renderers.md_renderer.MdRenderer.render_header` | دالة |
| `كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير_سوماريز` | `quartodoc.renderers.md_renderer.MdRenderer.summarize` | دالة |
| `كوارتودوك_رينديريرس_مد_رينديرير_مد_رينديرير_سيجناتور` | `quartodoc.renderers.md_renderer.MdRenderer.signature` | دالة |
| `كوارتودوك_فاليداتيون_فمت` | `quartodoc.validation.fmt` | دالة |
| `كوارتودوك_فاليداتيون_فمت_كل` | `quartodoc.validation.fmt_all` | دالة |
| `كوارتودوك_لياوت_اوتو` | `quartodoc.layout.Auto` | دالة |
| `كوارتودوك_لياوت_اوتو_خيارات` | `quartodoc.layout.AutoOptions` | دالة |
| `كوارتودوك_لياوت_باج` | `quartodoc.layout.Page` | دالة |
| `كوارتودوك_لياوت_تشويسيس_تشيلدرين` | `quartodoc.layout.ChoicesChildren` | دالة |
| `كوارتودوك_لياوت_دوك` | `quartodoc.layout.Doc` | دالة |
| `كوارتودوك_لياوت_دوك_اتريبوت` | `quartodoc.layout.DocAttribute` | دالة |
| `كوارتودوك_لياوت_دوك_فروم_جريف` | `quartodoc.layout.Doc.from_griffe` | دالة |
| `كوارتودوك_لياوت_دوك_فونكتيون` | `quartodoc.layout.DocFunction` | دالة |
| `كوارتودوك_لياوت_دوك_كلاس` | `quartodoc.layout.DocClass` | دالة |
| `كوارتودوك_لياوت_دوك_مودول` | `quartodoc.layout.DocModule` | دالة |
| `كوارتودوك_لياوت_سوماري_ديتيلس` | `quartodoc.layout.SummaryDetails` | دالة |
| `كوارتودوك_لياوت_سيكتيون` | `quartodoc.layout.Section` | دالة |
| `كوارتودوك_لياوت_عنصر` | `quartodoc.layout.Item` | دالة |
| `كوارتودوك_لياوت_لياوت` | `quartodoc.layout.Layout` | دالة |
| `كوارتودوك_لياوت_لينك` | `quartodoc.layout.Link` | دالة |
| `كوارتودوك_لياوت_ميسينج` | `quartodoc.layout.MISSING` | دالة |
| `كوارتودوك_لياوت_ميمبير_باج` | `quartodoc.layout.MemberPage` | دالة |
| `كوارتودوك_لياوت_نص` | `quartodoc.layout.Text` | دالة |
| `كوارتودوك_لياوت_ينتيرلاسيد` | `quartodoc.layout.Interlaced` | دالة |
| `كوارتودوك_ينتيرلينكس_بارس_رست_ستيل_ريف` | `quartodoc.interlinks.parse_rst_style_ref` | دالة |
| `كوارتودوك_ينتيرلينكس_بارس_مد_ستيل_لينك` | `quartodoc.interlinks.parse_md_style_link` | دالة |
| `كوارتودوك_ينتيرلينكس_تيست_سبيك` | `quartodoc.interlinks.TestSpec` | دالة |
| `كوارتودوك_ينتيرلينكس_تيست_سبيك_ينتري` | `quartodoc.interlinks.TestSpecEntry` | دالة |
| `كوارتودوك_ينتيرلينكس_جلب_مسار_إلى_روت` | `quartodoc.interlinks.get_path_to_root` | دالة |
| `كوارتودوك_ينتيرلينكس_ريف` | `quartodoc.interlinks.Ref` | دالة |
| `كوارتودوك_ينتيرلينكس_ريف_سينتاكس_خطأ` | `quartodoc.interlinks.RefSyntaxError` | دالة |
| `كوارتودوك_ينتيرلينكس_ريف_فروم_نص` | `quartodoc.interlinks.Ref.from_string` | دالة |
| `كوارتودوك_ينتيرلينكس_كود` | `quartodoc.interlinks.Code` | دالة |
| `كوارتودوك_ينتيرلينكس_لينك` | `quartodoc.interlinks.Link` | دالة |
| `كوارتودوك_ينتيرلينكس_ونتشانجيد` | `quartodoc.interlinks.Unchanged` | دالة |
| `كوارتودوك_ينتيرلينكس_ينف_لوكوب_خطأ` | `quartodoc.interlinks.InvLookupError` | دالة |
| `كوارتودوك_ينتيرلينكس_ينفينتوري_فروم_ورل` | `quartodoc.interlinks.inventory_from_url` | دالة |
| `كوارتودوك_ينتيرلينكس_ينفينتوريس` | `quartodoc.interlinks.Inventories` | دالة |
| `كوارتودوك_ينتيرلينكس_ينفينتوريس_باندوك_ريف_إلى_انتشور` | `quartodoc.interlinks.Inventories.pandoc_ref_to_anchor` | دالة |
| `كوارتودوك_ينتيرلينكس_ينفينتوريس_حمّل_ينفينتوري` | `quartodoc.interlinks.Inventories.load_inventory` | دالة |
| `كوارتودوك_ينتيرلينكس_ينفينتوريس_ريف_إلى_انتشور` | `quartodoc.interlinks.Inventories.ref_to_anchor` | دالة |
| `كوارتودوك_ينتيرلينكس_ينفينتوريس_عناصر` | `quartodoc.interlinks.Inventories.items` | دالة |
| `كوارتودوك_ينتيرلينكس_ينفينتوريس_فروم_عناصر` | `quartodoc.interlinks.Inventories.from_items` | دالة |
| `كوارتودوك_ينتيرلينكس_ينفينتوريس_فروم_كوارتو_إعداد` | `quartodoc.interlinks.Inventories.from_quarto_config` | دالة |
| `كوارتودوك_ينتيرلينكس_ينفينتوريس_لوكوب_ريفيرينك` | `quartodoc.interlinks.Inventories.lookup_reference` | دالة |
| `كوارتودوك_ينتيرلينكس_ينفينتوريس_نورماليز_رول` | `quartodoc.interlinks.Inventories.normalize_role` | دالة |
| `كوارتودوك_ينتيرلينكس_ينهانسيد_عنصر` | `quartodoc.interlinks.EnhancedItem` | دالة |
| `كوارتودوك_ينتيرلينكس_ينهانسيد_عنصر_ماك_سيمبل` | `quartodoc.interlinks.EnhancedItem.make_simple` | دالة |
| `كوارتودوك_ينفينتوري_إنشاء_ينفينتوري` | `quartodoc.inventory.create_inventory` | دالة |
| `كوارتودوك_ينفينتوري_كونفيرت_ينفينتوري` | `quartodoc.inventory.convert_inventory` | دالة |
| `كوارتودوك_باندوك_بلوكس_SEP` | `quartodoc.pandoc.blocks.SEP` | ثابت |
| `كوارتودوك_باندوك_بلوكس_يندينت` | `quartodoc.pandoc.blocks.INDENT` | ثابت |
| `كوارتودوك_باندوك_ينلينيس_SEP` | `quartodoc.pandoc.inlines.SEP` | ثابت |
| `كوارتودوك_بويلدير_بلويبرينت_TYPE_تشيكينج` | `quartodoc.builder.blueprint.TYPE_CHECKING` | ثابت |
| `كوارتودوك_بويلدير_وتيلس_بيدانتيك_ترانسفورمير_LOG` | `quartodoc.builder.utils.PydanticTransformer.LOG` | ثابت |
| `كوارتودوك_ينتيرلينكس_ENV_بروجيكت_ROOT` | `quartodoc.interlinks.ENV_PROJECT_ROOT` | ثابت |
