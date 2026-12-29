Last updated: 2026-12-16

# مكتبة litecli للغة APL

مكتبة litecli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `litecli`.

## التثبيت

```
عمار مكتبة تحميل litecli
```

أو من داخل مشروعك:

```apl
استورد litecli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `litecli`، فلازم تكون متسطبة:

```
pip install litecli
```

## الكلمات اللي بتضيفها

**189 عنصراً عربياً** (الدوال: 170، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليتيكلي_إعداد_إعداد_لوكاتيون` | `litecli.config.config_location` | دالة |
| `ليتيكلي_إعداد_اكتب_افتراضي_إعداد` | `litecli.config.write_default_config` | دالة |
| `ليتيكلي_إعداد_جلب_إعداد` | `litecli.config.get_config` | دالة |
| `ليتيكلي_إعداد_حمّل_إعداد` | `litecli.config.load_config` | دالة |
| `ليتيكلي_إعداد_وبجراد_إعداد` | `litecli.config.upgrade_config` | دالة |
| `ليتيكلي_إعداد_ينسور_دير_يكسيستس` | `litecli.config.ensure_dir_exists` | دالة |
| `ليتيكلي_باكاجيس_بارسيوتيلس_آخر_كلمة` | `litecli.packages.parseutils.last_word` | دالة |
| `ليتيكلي_باكاجيس_بارسيوتيلس_جد_بريف_كيورد` | `litecli.packages.parseutils.find_prev_keyword` | دالة |
| `ليتيكلي_باكاجيس_بارسيوتيلس_كويري_ستارتس_ويث` | `litecli.packages.parseutils.query_starts_with` | دالة |
| `ليتيكلي_باكاجيس_بارسيوتيلس_كويريس_بدء_ويث` | `litecli.packages.parseutils.queries_start_with` | دالة |
| `ليتيكلي_باكاجيس_بارسيوتيلس_هل_ديستروكتيف` | `litecli.packages.parseutils.is_destructive` | دالة |
| `ليتيكلي_باكاجيس_بارسيوتيلس_هل_سوبسيليكت` | `litecli.packages.parseutils.is_subselect` | دالة |
| `ليتيكلي_باكاجيس_بارسيوتيلس_يكستراكت_تابل_يدينتيفيرس` | `litecli.packages.parseutils.extract_table_identifiers` | دالة |
| `ليتيكلي_باكاجيس_بارسيوتيلس_يكستراكت_تابليس` | `litecli.packages.parseutils.extract_tables` | دالة |
| `ليتيكلي_باكاجيس_بارسيوتيلس_يكستراكت_فروم_جزء` | `litecli.packages.parseutils.extract_from_part` | دالة |
| `ليتيكلي_باكاجيس_برومبت_وتيلس_برومبت` | `litecli.packages.prompt_utils.prompt` | دالة |
| `ليتيكلي_باكاجيس_برومبت_وتيلس_كونفيرم` | `litecli.packages.prompt_utils.confirm` | دالة |
| `ليتيكلي_باكاجيس_برومبت_وتيلس_كونفيرم_ديستروكتيف_كويري` | `litecli.packages.prompt_utils.confirm_destructive_query` | دالة |
| `ليتيكلي_باكاجيس_برومبت_وتيلس_كونفيرم_منطقي_بارام_نوع` | `litecli.packages.prompt_utils.ConfirmBoolParamType` | دالة |
| `ليتيكلي_باكاجيس_برومبت_وتيلس_كونفيرم_منطقي_بارام_نوع_كونفيرت` | `litecli.packages.prompt_utils.ConfirmBoolParamType.convert` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_أنواع_DB_كورسور` | `litecli.packages.special.types.DBCursor` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_أنواع_DB_كورسور_فيتشال` | `litecli.packages.special.types.DBCursor.fetchall` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_أنواع_DB_كورسور_فيتشون` | `litecli.packages.special.types.DBCursor.fetchone` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_أنواع_DB_كورسور_يكسيكوت` | `litecli.packages.special.types.DBCursor.execute` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_حمّل_يكستينسيون` | `litecli.packages.special.dbcommands.load_extension` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_ديسكريب` | `litecli.packages.special.dbcommands.describe` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_ستاتوس` | `litecli.packages.special.dbcommands.status` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_شو_ستشيما` | `litecli.packages.special.dbcommands.show_schema` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_قائمة_تابليس` | `litecli.packages.special.dbcommands.list_tables` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_قائمة_داتاباسيس` | `litecli.packages.special.dbcommands.list_databases` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_قائمة_عروض` | `litecli.packages.special.dbcommands.list_views` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_قائمة_ينديكسيس` | `litecli.packages.special.dbcommands.list_indexes` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_يمبورت_ملف` | `litecli.packages.special.dbcommands.import_file` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_فافوريتيكويريس_فافوريت_كويريس` | `litecli.packages.special.favoritequeries.FavoriteQueries` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_فافوريتيكويريس_فافوريت_كويريس_احذف` | `litecli.packages.special.favoritequeries.FavoriteQueries.delete` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_فافوريتيكويريس_فافوريت_كويريس_جلب` | `litecli.packages.special.favoritequeries.FavoriteQueries.get` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_فافوريتيكويريس_فافوريت_كويريس_ساف` | `litecli.packages.special.favoritequeries.FavoriteQueries.save` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_فافوريتيكويريس_فافوريت_كويريس_قائمة` | `litecli.packages.special.favoritequeries.FavoriteQueries.list` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_لم_بويلد_كوماند_تري` | `litecli.packages.special.llm.build_command_tree` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_لم_جلب_كومبليتيونس` | `litecli.packages.special.llm.get_completions` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_لم_سقل_وسينج_لم` | `litecli.packages.special.llm.sql_using_llm` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_لم_شغّل_يكستيرنال_كمد` | `litecli.packages.special.llm.run_external_cmd` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_لم_فينيش_يتيراتيون` | `litecli.packages.special.llm.FinishIteration` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_لم_هاندل_لم` | `litecli.packages.special.llm.handle_llm` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_لم_هل_لم_كوماند` | `litecli.packages.special.llm.is_llm_command` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_لم_ينسور_ليتيكلي_تيمبلات` | `litecli.packages.special.llm.ensure_litecli_template` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_ارجومينت_ميسينج` | `litecli.packages.special.main.ArgumentMissing` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_بارس_سبيسيال_كوماند` | `litecli.packages.special.main.parse_special_command` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_ريجيستير_سبيسيال_كوماند` | `litecli.packages.special.main.register_special_command` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_سبيسيال_كوماند` | `litecli.packages.special.main.SpecialCommand` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_سبيسيال_كوماند_2` | `litecli.packages.special.main.special_command` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_ستوب` | `litecli.packages.special.main.stub` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_شو_هيلب` | `litecli.packages.special.main.show_help` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_فيربوسيتي` | `litecli.packages.special.main.Verbosity` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_كوماند_نوت_فاوند` | `litecli.packages.special.main.CommandNotFound` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_كويت` | `litecli.packages.special.main.quit` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_مين_يكسيكوت` | `litecli.packages.special.main.execute` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_وتيلس_تشيك_يف_سقليتيدوتكوماند` | `litecli.packages.special.utils.check_if_sqlitedotcommand` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_وتيلس_فورمات_وبتيم` | `litecli.packages.special.utils.format_uptime` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_وتيلس_هاندل_كد_كوماند` | `litecli.packages.special.utils.handle_cd_command` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يكسبورت` | `litecli.packages.special.export` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_أغلق_تي` | `litecli.packages.special.iocommands.close_tee` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_احذف_فافوريت_كويري` | `litecli.packages.special.iocommands.delete_favorite_query` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_افتح_يكستيرنال_يديتور` | `litecli.packages.special.iocommands.open_external_editor` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_اكتب_بيب_ونك` | `litecli.packages.special.iocommands.write_pipe_once` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_اكتب_تي` | `litecli.packages.special.iocommands.write_tee` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_اكتب_ونك` | `litecli.packages.special.iocommands.write_once` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_بارسيرجفيل` | `litecli.packages.special.iocommands.parseargfile` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_جلب_فيلينام` | `litecli.packages.special.iocommands.get_filename` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_جلب_يديتور_كويري` | `litecli.packages.special.iocommands.get_editor_query` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ديسابل_باجير` | `litecli.packages.special.iocommands.disable_pager` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ساف_فافوريت_كويري` | `litecli.packages.special.iocommands.save_favorite_query` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_سوبست_فافوريت_كويري_ارجس` | `litecli.packages.special.iocommands.subst_favorite_query_args` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_باجير` | `litecli.packages.special.iocommands.set_pager` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_باجير_ينابليد` | `litecli.packages.special.iocommands.set_pager_enabled` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_بيب_ونك` | `litecli.packages.special.iocommands.set_pipe_once` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_تي` | `litecli.packages.special.iocommands.set_tee` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_فافوريت_كويريس` | `litecli.packages.special.iocommands.set_favorite_queries` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_ونك` | `litecli.packages.special.iocommands.set_once` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_يكسبانديد_اوتبوت` | `litecli.packages.special.iocommands.set_expanded_output` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_قائمة_فافوريت_كويريس` | `litecli.packages.special.iocommands.list_favorite_queries` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_نو_تي` | `litecli.packages.special.iocommands.no_tee` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_هل_باجير_ينابليد` | `litecli.packages.special.iocommands.is_pager_enabled` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_هل_يكسبانديد_اوتبوت` | `litecli.packages.special.iocommands.is_expanded_output` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_واتش_كويري` | `litecli.packages.special.iocommands.watch_query` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ونسيت_بيب_ونك_يف_وريتين` | `litecli.packages.special.iocommands.unset_pipe_once_if_written` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ونسيت_ونك_يف_وريتين` | `litecli.packages.special.iocommands.unset_once_if_written` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_يديتور_كوماند` | `litecli.packages.special.iocommands.editor_command` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_يكسيكوت_سيستيم_كوماند` | `litecli.packages.special.iocommands.execute_system_command` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_يكسيكوت_فافوريت_كويري` | `litecli.packages.special.iocommands.execute_favorite_query` | دالة |
| `ليتيكلي_باكاجيس_فيليباثس_بارس_مسار` | `litecli.packages.filepaths.parse_path` | دالة |
| `ليتيكلي_باكاجيس_فيليباثس_دير_مسار_يكسيستس` | `litecli.packages.filepaths.dir_path_exists` | دالة |
| `ليتيكلي_باكاجيس_فيليباثس_سوجيست_مسار` | `litecli.packages.filepaths.suggest_path` | دالة |
| `ليتيكلي_باكاجيس_فيليباثس_قائمة_مسار` | `litecli.packages.filepaths.list_path` | دالة |
| `ليتيكلي_باكاجيس_فيليباثس_كومبليت_مسار` | `litecli.packages.filepaths.complete_path` | دالة |
| `ليتيكلي_باكاجيس_كومبليتيون_ينجين_سوجيست_باسيد_عند_آخر_توكين` | `litecli.packages.completion_engine.suggest_based_on_last_token` | دالة |
| `ليتيكلي_باكاجيس_كومبليتيون_ينجين_سوجيست_سبيسيال` | `litecli.packages.completion_engine.suggest_special` | دالة |
| `ليتيكلي_باكاجيس_كومبليتيون_ينجين_سوجيست_نوع` | `litecli.packages.completion_engine.suggest_type` | دالة |
| `ليتيكلي_باكاجيس_كومبليتيون_ينجين_يدينتيفيس` | `litecli.packages.completion_engine.identifies` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير` | `litecli.sqlcompleter.SQLCompleter` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_بوبولات_ستشيما_وبجيكتس` | `litecli.sqlcompleter.SQLCompleter.populate_schema_objects` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_بوبولات_سكوبيد_كولس` | `litecli.sqlcompleter.SQLCompleter.populate_scoped_cols` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_جد_فيليس` | `litecli.sqlcompleter.SQLCompleter.find_files` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_جد_مطابقات` | `litecli.sqlcompleter.SQLCompleter.find_matches` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_جلب_كومبليتيونس` | `litecli.sqlcompleter.SQLCompleter.get_completions` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_ريسيت_كومبليتيونس` | `litecli.sqlcompleter.SQLCompleter.reset_completions` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_ضبط_دبنام` | `litecli.sqlcompleter.SQLCompleter.set_dbname` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_داتاباس_ناميس` | `litecli.sqlcompleter.SQLCompleter.extend_database_names` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_ريلاتيونس` | `litecli.sqlcompleter.SQLCompleter.extend_relations` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_سبيسيال_كوماندس` | `litecli.sqlcompleter.SQLCompleter.extend_special_commands` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_ستشيماتا` | `litecli.sqlcompleter.SQLCompleter.extend_schemata` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_فونكتيونس` | `litecli.sqlcompleter.SQLCompleter.extend_functions` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_كولومنس` | `litecli.sqlcompleter.SQLCompleter.extend_columns` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_كيوردس` | `litecli.sqlcompleter.SQLCompleter.extend_keywords` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_ونيسكاب_اسم` | `litecli.sqlcompleter.SQLCompleter.unescape_name` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_يسكاب_اسم` | `litecli.sqlcompleter.SQLCompleter.escape_name` | دالة |
| `ليتيكلي_سقلكومبليتير_SQL_كومبليتير_يسكابيد_ناميس` | `litecli.sqlcompleter.SQLCompleter.escaped_names` | دالة |
| `ليتيكلي_سقليكسيكوت_SQL_يكسيكوت` | `litecli.sqlexecute.SQLExecute` | دالة |
| `ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_تابل_كولومنس` | `litecli.sqlexecute.SQLExecute.table_columns` | دالة |
| `ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_تابليس` | `litecli.sqlexecute.SQLExecute.tables` | دالة |
| `ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_جلب_نتيجة` | `litecli.sqlexecute.SQLExecute.get_result` | دالة |
| `ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_داتاباسيس` | `litecli.sqlexecute.SQLExecute.databases` | دالة |
| `ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_سيرفير_نوع` | `litecli.sqlexecute.SQLExecute.server_type` | دالة |
| `ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_شغّل` | `litecli.sqlexecute.SQLExecute.run` | دالة |
| `ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_فونكتيونس` | `litecli.sqlexecute.SQLExecute.functions` | دالة |
| `ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_كونيكت` | `litecli.sqlexecute.SQLExecute.connect` | دالة |
| `ليتيكلي_كليبوفير_كلي_هل_مولتيلين` | `litecli.clibuffer.cli_is_multiline` | دالة |
| `ليتيكلي_كليتولبار_إنشاء_تولبار_توكينس_فونك` | `litecli.clitoolbar.create_toolbar_tokens_func` | دالة |
| `ليتيكلي_كليستيل_بارس_بيجمينتس_ستيل` | `litecli.clistyle.parse_pygments_style` | دالة |
| `ليتيكلي_كليستيل_ستيل_فاكتوري` | `litecli.clistyle.style_factory` | دالة |
| `ليتيكلي_كليستيل_ستيل_فاكتوري_اوتبوت` | `litecli.clistyle.style_factory_output` | دالة |
| `ليتيكلي_كومبليتيون_ريفريشير_ريفريش_تابليس` | `litecli.completion_refresher.refresh_tables` | دالة |
| `ليتيكلي_كومبليتيون_ريفريشير_ريفريش_داتاباسيس` | `litecli.completion_refresher.refresh_databases` | دالة |
| `ليتيكلي_كومبليتيون_ريفريشير_ريفريش_سبيسيال` | `litecli.completion_refresher.refresh_special` | دالة |
| `ليتيكلي_كومبليتيون_ريفريشير_ريفريش_ستشيماتا` | `litecli.completion_refresher.refresh_schemata` | دالة |
| `ليتيكلي_كومبليتيون_ريفريشير_ريفريش_فونكتيونس` | `litecli.completion_refresher.refresh_functions` | دالة |
| `ليتيكلي_كومبليتيون_ريفريشير_ريفريشير` | `litecli.completion_refresher.refresher` | دالة |
| `ليتيكلي_كومبليتيون_ريفريشير_كومبليتيون_ريفريشير` | `litecli.completion_refresher.CompletionRefresher` | دالة |
| `ليتيكلي_كومبليتيون_ريفريشير_كومبليتيون_ريفريشير_ريفريش` | `litecli.completion_refresher.CompletionRefresher.refresh` | دالة |
| `ليتيكلي_كومبليتيون_ريفريشير_كومبليتيون_ريفريشير_هل_ريفريشينج` | `litecli.completion_refresher.CompletionRefresher.is_refreshing` | دالة |
| `ليتيكلي_ليكسير_ليت_كلي_ليكسير` | `litecli.lexer.LiteCliLexer` | دالة |
| `ليتيكلي_مفتاح_بيندينجس_كلي_بيندينجس` | `litecli.key_bindings.cli_bindings` | دالة |
| `ليتيكلي_مين_كويري` | `litecli.main.Query` | دالة |
| `ليتيكلي_مين_ليت_كلي` | `litecli.main.LiteCli` | دالة |
| `ليتيكلي_مين_ليت_كلي_اقرأ_مي_كنف_فيليس` | `litecli.main.LiteCli.read_my_cnf_files` | دالة |
| `ليتيكلي_مين_ليت_كلي_اوتبوت` | `litecli.main.LiteCli.output` | دالة |
| `ليتيكلي_مين_ليت_كلي_تشانج_برومبت_فورمات` | `litecli.main.LiteCli.change_prompt_format` | دالة |
| `ليتيكلي_مين_ليت_كلي_تشانج_تابل_فورمات` | `litecli.main.LiteCli.change_table_format` | دالة |
| `ليتيكلي_مين_ليت_كلي_تشانج_دب` | `litecli.main.LiteCli.change_db` | دالة |
| `ليتيكلي_مين_ليت_كلي_جلب_آخر_كويري` | `litecli.main.LiteCli.get_last_query` | دالة |
| `ليتيكلي_مين_ليت_كلي_جلب_اوتبوت_مارجين` | `litecli.main.LiteCli.get_output_margin` | دالة |
| `ليتيكلي_مين_ليت_كلي_جلب_برومبت` | `litecli.main.LiteCli.get_prompt` | دالة |
| `ليتيكلي_مين_ليت_كلي_جلب_ريسيرفيد_سباك` | `litecli.main.LiteCli.get_reserved_space` | دالة |
| `ليتيكلي_مين_ليت_كلي_جلب_كومبليتيونس` | `litecli.main.LiteCli.get_completions` | دالة |
| `ليتيكلي_مين_ليت_كلي_ريجيستير_سبيسيال_كوماندس` | `litecli.main.LiteCli.register_special_commands` | دالة |
| `ليتيكلي_مين_ليت_كلي_ريفريش_كومبليتيونس` | `litecli.main.LiteCli.refresh_completions` | دالة |
| `ليتيكلي_مين_ليت_كلي_سجل_اوتبوت` | `litecli.main.LiteCli.log_output` | دالة |
| `ليتيكلي_مين_ليت_كلي_شغّل_كلي` | `litecli.main.LiteCli.run_cli` | دالة |
| `ليتيكلي_مين_ليت_كلي_شغّل_كويري` | `litecli.main.LiteCli.run_query` | دالة |
| `ليتيكلي_مين_ليت_كلي_فورمات_اوتبوت` | `litecli.main.LiteCli.format_output` | دالة |
| `ليتيكلي_مين_ليت_كلي_كونفيجور_باجير` | `litecli.main.LiteCli.configure_pager` | دالة |
| `ليتيكلي_مين_ليت_كلي_كونيكت` | `litecli.main.LiteCli.connect` | دالة |
| `ليتيكلي_مين_ليت_كلي_هاندل_يديتور_كوماند` | `litecli.main.LiteCli.handle_editor_command` | دالة |
| `ليتيكلي_مين_ليت_كلي_يتشو` | `litecli.main.LiteCli.echo` | دالة |
| `ليتيكلي_مين_ليت_كلي_يكسيكوت_فروم_ملف` | `litecli.main.LiteCli.execute_from_file` | دالة |
| `ليتيكلي_مين_ليت_كلي_ينيتياليز_تسجيل` | `litecli.main.LiteCli.initialize_logging` | دالة |
| `ليتيكلي_مين_نيد_كومبليتيون_ريسيت` | `litecli.main.need_completion_reset` | دالة |
| `ليتيكلي_مين_نيد_كومبليتيون_ريفريش` | `litecli.main.need_completion_refresh` | دالة |
| `ليتيكلي_مين_هل_سيليكت` | `litecli.main.is_select` | دالة |
| `ليتيكلي_مين_هل_موتاتينج` | `litecli.main.is_mutating` | دالة |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_RAW_QUERY` | `litecli.packages.special.dbcommands.RAW_QUERY` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_بارسيد_QUERY` | `litecli.packages.special.dbcommands.PARSED_QUERY` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_لم_LLM_CLI_يمبورتيد` | `litecli.packages.special.llm.LLM_CLI_IMPORTED` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_لم_LLM_تيمبلات_NAME` | `litecli.packages.special.llm.LLM_TEMPLATE_NAME` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_لم_LLM_يمبورتيد` | `litecli.packages.special.llm.LLM_IMPORTED` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_لم_NEED_ديبيندينسيس` | `litecli.packages.special.llm.NEED_DEPENDENCIES` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_لم_USAGE` | `litecli.packages.special.llm.USAGE` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_لم_برومبت` | `litecli.packages.special.llm.PROMPT` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_مين_LLM_يمبورتيد` | `litecli.packages.special.main.LLM_IMPORTED` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_مين_NO_QUERY` | `litecli.packages.special.main.NO_QUERY` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_مين_RAW_QUERY` | `litecli.packages.special.main.RAW_QUERY` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_مين_بارسيد_QUERY` | `litecli.packages.special.main.PARSED_QUERY` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_NO_QUERY` | `litecli.packages.special.iocommands.NO_QUERY` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_PAGER_ينابليد` | `litecli.packages.special.iocommands.PAGER_ENABLED` | ثابت |
| `ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_بارسيد_QUERY` | `litecli.packages.special.iocommands.PARSED_QUERY` | ثابت |
| `ليتيكلي_كليبوفير_افتراضي_بوفير` | `litecli.clibuffer.DEFAULT_BUFFER` | ثابت |
| `ليتيكلي_مين_NO_QUERY` | `litecli.main.NO_QUERY` | ثابت |
| `ليتيكلي_مين_افتراضي_بوفير` | `litecli.main.DEFAULT_BUFFER` | ثابت |
| `ليتيكلي_مين_باكاج_ROOT` | `litecli.main.PACKAGE_ROOT` | ثابت |
