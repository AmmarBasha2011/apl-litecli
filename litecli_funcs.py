"""مولّد تلقائياً — مكتبة litecli لـ APL.

مكتبة litecli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية litecli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LITECLI_FUNCS = {
    "ليتيكلي_إعداد_إعداد_لوكاتيون": "litecli.config.config_location",
    "ليتيكلي_إعداد_اكتب_افتراضي_إعداد": "litecli.config.write_default_config",
    "ليتيكلي_إعداد_جلب_إعداد": "litecli.config.get_config",
    "ليتيكلي_إعداد_حمّل_إعداد": "litecli.config.load_config",
    "ليتيكلي_إعداد_وبجراد_إعداد": "litecli.config.upgrade_config",
    "ليتيكلي_إعداد_ينسور_دير_يكسيستس": "litecli.config.ensure_dir_exists",
    "ليتيكلي_باكاجيس_بارسيوتيلس_آخر_كلمة": "litecli.packages.parseutils.last_word",
    "ليتيكلي_باكاجيس_بارسيوتيلس_جد_بريف_كيورد": "litecli.packages.parseutils.find_prev_keyword",
    "ليتيكلي_باكاجيس_بارسيوتيلس_كويري_ستارتس_ويث": "litecli.packages.parseutils.query_starts_with",
    "ليتيكلي_باكاجيس_بارسيوتيلس_كويريس_بدء_ويث": "litecli.packages.parseutils.queries_start_with",
    "ليتيكلي_باكاجيس_بارسيوتيلس_هل_ديستروكتيف": "litecli.packages.parseutils.is_destructive",
    "ليتيكلي_باكاجيس_بارسيوتيلس_هل_سوبسيليكت": "litecli.packages.parseutils.is_subselect",
    "ليتيكلي_باكاجيس_بارسيوتيلس_يكستراكت_تابل_يدينتيفيرس": "litecli.packages.parseutils.extract_table_identifiers",
    "ليتيكلي_باكاجيس_بارسيوتيلس_يكستراكت_تابليس": "litecli.packages.parseutils.extract_tables",
    "ليتيكلي_باكاجيس_بارسيوتيلس_يكستراكت_فروم_جزء": "litecli.packages.parseutils.extract_from_part",
    "ليتيكلي_باكاجيس_برومبت_وتيلس_برومبت": "litecli.packages.prompt_utils.prompt",
    "ليتيكلي_باكاجيس_برومبت_وتيلس_كونفيرم": "litecli.packages.prompt_utils.confirm",
    "ليتيكلي_باكاجيس_برومبت_وتيلس_كونفيرم_ديستروكتيف_كويري": "litecli.packages.prompt_utils.confirm_destructive_query",
    "ليتيكلي_باكاجيس_برومبت_وتيلس_كونفيرم_منطقي_بارام_نوع": "litecli.packages.prompt_utils.ConfirmBoolParamType",
    "ليتيكلي_باكاجيس_برومبت_وتيلس_كونفيرم_منطقي_بارام_نوع_كونفيرت": "litecli.packages.prompt_utils.ConfirmBoolParamType.convert",
    "ليتيكلي_باكاجيس_سبيسيال_أنواع_DB_كورسور": "litecli.packages.special.types.DBCursor",
    "ليتيكلي_باكاجيس_سبيسيال_أنواع_DB_كورسور_فيتشال": "litecli.packages.special.types.DBCursor.fetchall",
    "ليتيكلي_باكاجيس_سبيسيال_أنواع_DB_كورسور_فيتشون": "litecli.packages.special.types.DBCursor.fetchone",
    "ليتيكلي_باكاجيس_سبيسيال_أنواع_DB_كورسور_يكسيكوت": "litecli.packages.special.types.DBCursor.execute",
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_حمّل_يكستينسيون": "litecli.packages.special.dbcommands.load_extension",
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_ديسكريب": "litecli.packages.special.dbcommands.describe",
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_ستاتوس": "litecli.packages.special.dbcommands.status",
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_شو_ستشيما": "litecli.packages.special.dbcommands.show_schema",
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_قائمة_تابليس": "litecli.packages.special.dbcommands.list_tables",
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_قائمة_داتاباسيس": "litecli.packages.special.dbcommands.list_databases",
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_قائمة_عروض": "litecli.packages.special.dbcommands.list_views",
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_قائمة_ينديكسيس": "litecli.packages.special.dbcommands.list_indexes",
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_يمبورت_ملف": "litecli.packages.special.dbcommands.import_file",
    "ليتيكلي_باكاجيس_سبيسيال_فافوريتيكويريس_فافوريت_كويريس": "litecli.packages.special.favoritequeries.FavoriteQueries",
    "ليتيكلي_باكاجيس_سبيسيال_فافوريتيكويريس_فافوريت_كويريس_احذف": "litecli.packages.special.favoritequeries.FavoriteQueries.delete",
    "ليتيكلي_باكاجيس_سبيسيال_فافوريتيكويريس_فافوريت_كويريس_جلب": "litecli.packages.special.favoritequeries.FavoriteQueries.get",
    "ليتيكلي_باكاجيس_سبيسيال_فافوريتيكويريس_فافوريت_كويريس_ساف": "litecli.packages.special.favoritequeries.FavoriteQueries.save",
    "ليتيكلي_باكاجيس_سبيسيال_فافوريتيكويريس_فافوريت_كويريس_قائمة": "litecli.packages.special.favoritequeries.FavoriteQueries.list",
    "ليتيكلي_باكاجيس_سبيسيال_لم_بويلد_كوماند_تري": "litecli.packages.special.llm.build_command_tree",
    "ليتيكلي_باكاجيس_سبيسيال_لم_جلب_كومبليتيونس": "litecli.packages.special.llm.get_completions",
    "ليتيكلي_باكاجيس_سبيسيال_لم_سقل_وسينج_لم": "litecli.packages.special.llm.sql_using_llm",
    "ليتيكلي_باكاجيس_سبيسيال_لم_شغّل_يكستيرنال_كمد": "litecli.packages.special.llm.run_external_cmd",
    "ليتيكلي_باكاجيس_سبيسيال_لم_فينيش_يتيراتيون": "litecli.packages.special.llm.FinishIteration",
    "ليتيكلي_باكاجيس_سبيسيال_لم_هاندل_لم": "litecli.packages.special.llm.handle_llm",
    "ليتيكلي_باكاجيس_سبيسيال_لم_هل_لم_كوماند": "litecli.packages.special.llm.is_llm_command",
    "ليتيكلي_باكاجيس_سبيسيال_لم_ينسور_ليتيكلي_تيمبلات": "litecli.packages.special.llm.ensure_litecli_template",
    "ليتيكلي_باكاجيس_سبيسيال_مين_ارجومينت_ميسينج": "litecli.packages.special.main.ArgumentMissing",
    "ليتيكلي_باكاجيس_سبيسيال_مين_بارس_سبيسيال_كوماند": "litecli.packages.special.main.parse_special_command",
    "ليتيكلي_باكاجيس_سبيسيال_مين_ريجيستير_سبيسيال_كوماند": "litecli.packages.special.main.register_special_command",
    "ليتيكلي_باكاجيس_سبيسيال_مين_سبيسيال_كوماند": "litecli.packages.special.main.SpecialCommand",
    "ليتيكلي_باكاجيس_سبيسيال_مين_سبيسيال_كوماند_2": "litecli.packages.special.main.special_command",
    "ليتيكلي_باكاجيس_سبيسيال_مين_ستوب": "litecli.packages.special.main.stub",
    "ليتيكلي_باكاجيس_سبيسيال_مين_شو_هيلب": "litecli.packages.special.main.show_help",
    "ليتيكلي_باكاجيس_سبيسيال_مين_فيربوسيتي": "litecli.packages.special.main.Verbosity",
    "ليتيكلي_باكاجيس_سبيسيال_مين_كوماند_نوت_فاوند": "litecli.packages.special.main.CommandNotFound",
    "ليتيكلي_باكاجيس_سبيسيال_مين_كويت": "litecli.packages.special.main.quit",
    "ليتيكلي_باكاجيس_سبيسيال_مين_يكسيكوت": "litecli.packages.special.main.execute",
    "ليتيكلي_باكاجيس_سبيسيال_وتيلس_تشيك_يف_سقليتيدوتكوماند": "litecli.packages.special.utils.check_if_sqlitedotcommand",
    "ليتيكلي_باكاجيس_سبيسيال_وتيلس_فورمات_وبتيم": "litecli.packages.special.utils.format_uptime",
    "ليتيكلي_باكاجيس_سبيسيال_وتيلس_هاندل_كد_كوماند": "litecli.packages.special.utils.handle_cd_command",
    "ليتيكلي_باكاجيس_سبيسيال_يكسبورت": "litecli.packages.special.export",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_أغلق_تي": "litecli.packages.special.iocommands.close_tee",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_احذف_فافوريت_كويري": "litecli.packages.special.iocommands.delete_favorite_query",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_افتح_يكستيرنال_يديتور": "litecli.packages.special.iocommands.open_external_editor",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_اكتب_بيب_ونك": "litecli.packages.special.iocommands.write_pipe_once",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_اكتب_تي": "litecli.packages.special.iocommands.write_tee",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_اكتب_ونك": "litecli.packages.special.iocommands.write_once",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_بارسيرجفيل": "litecli.packages.special.iocommands.parseargfile",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_جلب_فيلينام": "litecli.packages.special.iocommands.get_filename",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_جلب_يديتور_كويري": "litecli.packages.special.iocommands.get_editor_query",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ديسابل_باجير": "litecli.packages.special.iocommands.disable_pager",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ساف_فافوريت_كويري": "litecli.packages.special.iocommands.save_favorite_query",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_سوبست_فافوريت_كويري_ارجس": "litecli.packages.special.iocommands.subst_favorite_query_args",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_باجير": "litecli.packages.special.iocommands.set_pager",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_باجير_ينابليد": "litecli.packages.special.iocommands.set_pager_enabled",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_بيب_ونك": "litecli.packages.special.iocommands.set_pipe_once",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_تي": "litecli.packages.special.iocommands.set_tee",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_فافوريت_كويريس": "litecli.packages.special.iocommands.set_favorite_queries",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_ونك": "litecli.packages.special.iocommands.set_once",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ضبط_يكسبانديد_اوتبوت": "litecli.packages.special.iocommands.set_expanded_output",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_قائمة_فافوريت_كويريس": "litecli.packages.special.iocommands.list_favorite_queries",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_نو_تي": "litecli.packages.special.iocommands.no_tee",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_هل_باجير_ينابليد": "litecli.packages.special.iocommands.is_pager_enabled",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_هل_يكسبانديد_اوتبوت": "litecli.packages.special.iocommands.is_expanded_output",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_واتش_كويري": "litecli.packages.special.iocommands.watch_query",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ونسيت_بيب_ونك_يف_وريتين": "litecli.packages.special.iocommands.unset_pipe_once_if_written",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_ونسيت_ونك_يف_وريتين": "litecli.packages.special.iocommands.unset_once_if_written",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_يديتور_كوماند": "litecli.packages.special.iocommands.editor_command",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_يكسيكوت_سيستيم_كوماند": "litecli.packages.special.iocommands.execute_system_command",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_يكسيكوت_فافوريت_كويري": "litecli.packages.special.iocommands.execute_favorite_query",
    "ليتيكلي_باكاجيس_فيليباثس_بارس_مسار": "litecli.packages.filepaths.parse_path",
    "ليتيكلي_باكاجيس_فيليباثس_دير_مسار_يكسيستس": "litecli.packages.filepaths.dir_path_exists",
    "ليتيكلي_باكاجيس_فيليباثس_سوجيست_مسار": "litecli.packages.filepaths.suggest_path",
    "ليتيكلي_باكاجيس_فيليباثس_قائمة_مسار": "litecli.packages.filepaths.list_path",
    "ليتيكلي_باكاجيس_فيليباثس_كومبليت_مسار": "litecli.packages.filepaths.complete_path",
    "ليتيكلي_باكاجيس_كومبليتيون_ينجين_سوجيست_باسيد_عند_آخر_توكين": "litecli.packages.completion_engine.suggest_based_on_last_token",
    "ليتيكلي_باكاجيس_كومبليتيون_ينجين_سوجيست_سبيسيال": "litecli.packages.completion_engine.suggest_special",
    "ليتيكلي_باكاجيس_كومبليتيون_ينجين_سوجيست_نوع": "litecli.packages.completion_engine.suggest_type",
    "ليتيكلي_باكاجيس_كومبليتيون_ينجين_يدينتيفيس": "litecli.packages.completion_engine.identifies",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير": "litecli.sqlcompleter.SQLCompleter",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_بوبولات_ستشيما_وبجيكتس": "litecli.sqlcompleter.SQLCompleter.populate_schema_objects",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_بوبولات_سكوبيد_كولس": "litecli.sqlcompleter.SQLCompleter.populate_scoped_cols",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_جد_فيليس": "litecli.sqlcompleter.SQLCompleter.find_files",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_جد_مطابقات": "litecli.sqlcompleter.SQLCompleter.find_matches",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_جلب_كومبليتيونس": "litecli.sqlcompleter.SQLCompleter.get_completions",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_ريسيت_كومبليتيونس": "litecli.sqlcompleter.SQLCompleter.reset_completions",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_ضبط_دبنام": "litecli.sqlcompleter.SQLCompleter.set_dbname",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_داتاباس_ناميس": "litecli.sqlcompleter.SQLCompleter.extend_database_names",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_ريلاتيونس": "litecli.sqlcompleter.SQLCompleter.extend_relations",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_سبيسيال_كوماندس": "litecli.sqlcompleter.SQLCompleter.extend_special_commands",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_ستشيماتا": "litecli.sqlcompleter.SQLCompleter.extend_schemata",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_فونكتيونس": "litecli.sqlcompleter.SQLCompleter.extend_functions",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_كولومنس": "litecli.sqlcompleter.SQLCompleter.extend_columns",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_مدّد_كيوردس": "litecli.sqlcompleter.SQLCompleter.extend_keywords",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_ونيسكاب_اسم": "litecli.sqlcompleter.SQLCompleter.unescape_name",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_يسكاب_اسم": "litecli.sqlcompleter.SQLCompleter.escape_name",
    "ليتيكلي_سقلكومبليتير_SQL_كومبليتير_يسكابيد_ناميس": "litecli.sqlcompleter.SQLCompleter.escaped_names",
    "ليتيكلي_سقليكسيكوت_SQL_يكسيكوت": "litecli.sqlexecute.SQLExecute",
    "ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_تابل_كولومنس": "litecli.sqlexecute.SQLExecute.table_columns",
    "ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_تابليس": "litecli.sqlexecute.SQLExecute.tables",
    "ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_جلب_نتيجة": "litecli.sqlexecute.SQLExecute.get_result",
    "ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_داتاباسيس": "litecli.sqlexecute.SQLExecute.databases",
    "ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_سيرفير_نوع": "litecli.sqlexecute.SQLExecute.server_type",
    "ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_شغّل": "litecli.sqlexecute.SQLExecute.run",
    "ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_فونكتيونس": "litecli.sqlexecute.SQLExecute.functions",
    "ليتيكلي_سقليكسيكوت_SQL_يكسيكوت_كونيكت": "litecli.sqlexecute.SQLExecute.connect",
    "ليتيكلي_كليبوفير_كلي_هل_مولتيلين": "litecli.clibuffer.cli_is_multiline",
    "ليتيكلي_كليتولبار_إنشاء_تولبار_توكينس_فونك": "litecli.clitoolbar.create_toolbar_tokens_func",
    "ليتيكلي_كليستيل_بارس_بيجمينتس_ستيل": "litecli.clistyle.parse_pygments_style",
    "ليتيكلي_كليستيل_ستيل_فاكتوري": "litecli.clistyle.style_factory",
    "ليتيكلي_كليستيل_ستيل_فاكتوري_اوتبوت": "litecli.clistyle.style_factory_output",
    "ليتيكلي_كومبليتيون_ريفريشير_ريفريش_تابليس": "litecli.completion_refresher.refresh_tables",
    "ليتيكلي_كومبليتيون_ريفريشير_ريفريش_داتاباسيس": "litecli.completion_refresher.refresh_databases",
    "ليتيكلي_كومبليتيون_ريفريشير_ريفريش_سبيسيال": "litecli.completion_refresher.refresh_special",
    "ليتيكلي_كومبليتيون_ريفريشير_ريفريش_ستشيماتا": "litecli.completion_refresher.refresh_schemata",
    "ليتيكلي_كومبليتيون_ريفريشير_ريفريش_فونكتيونس": "litecli.completion_refresher.refresh_functions",
    "ليتيكلي_كومبليتيون_ريفريشير_ريفريشير": "litecli.completion_refresher.refresher",
    "ليتيكلي_كومبليتيون_ريفريشير_كومبليتيون_ريفريشير": "litecli.completion_refresher.CompletionRefresher",
    "ليتيكلي_كومبليتيون_ريفريشير_كومبليتيون_ريفريشير_ريفريش": "litecli.completion_refresher.CompletionRefresher.refresh",
    "ليتيكلي_كومبليتيون_ريفريشير_كومبليتيون_ريفريشير_هل_ريفريشينج": "litecli.completion_refresher.CompletionRefresher.is_refreshing",
    "ليتيكلي_ليكسير_ليت_كلي_ليكسير": "litecli.lexer.LiteCliLexer",
    "ليتيكلي_مفتاح_بيندينجس_كلي_بيندينجس": "litecli.key_bindings.cli_bindings",
    "ليتيكلي_مين_كويري": "litecli.main.Query",
    "ليتيكلي_مين_ليت_كلي": "litecli.main.LiteCli",
    "ليتيكلي_مين_ليت_كلي_اقرأ_مي_كنف_فيليس": "litecli.main.LiteCli.read_my_cnf_files",
    "ليتيكلي_مين_ليت_كلي_اوتبوت": "litecli.main.LiteCli.output",
    "ليتيكلي_مين_ليت_كلي_تشانج_برومبت_فورمات": "litecli.main.LiteCli.change_prompt_format",
    "ليتيكلي_مين_ليت_كلي_تشانج_تابل_فورمات": "litecli.main.LiteCli.change_table_format",
    "ليتيكلي_مين_ليت_كلي_تشانج_دب": "litecli.main.LiteCli.change_db",
    "ليتيكلي_مين_ليت_كلي_جلب_آخر_كويري": "litecli.main.LiteCli.get_last_query",
    "ليتيكلي_مين_ليت_كلي_جلب_اوتبوت_مارجين": "litecli.main.LiteCli.get_output_margin",
    "ليتيكلي_مين_ليت_كلي_جلب_برومبت": "litecli.main.LiteCli.get_prompt",
    "ليتيكلي_مين_ليت_كلي_جلب_ريسيرفيد_سباك": "litecli.main.LiteCli.get_reserved_space",
    "ليتيكلي_مين_ليت_كلي_جلب_كومبليتيونس": "litecli.main.LiteCli.get_completions",
    "ليتيكلي_مين_ليت_كلي_ريجيستير_سبيسيال_كوماندس": "litecli.main.LiteCli.register_special_commands",
    "ليتيكلي_مين_ليت_كلي_ريفريش_كومبليتيونس": "litecli.main.LiteCli.refresh_completions",
    "ليتيكلي_مين_ليت_كلي_سجل_اوتبوت": "litecli.main.LiteCli.log_output",
    "ليتيكلي_مين_ليت_كلي_شغّل_كلي": "litecli.main.LiteCli.run_cli",
    "ليتيكلي_مين_ليت_كلي_شغّل_كويري": "litecli.main.LiteCli.run_query",
    "ليتيكلي_مين_ليت_كلي_فورمات_اوتبوت": "litecli.main.LiteCli.format_output",
    "ليتيكلي_مين_ليت_كلي_كونفيجور_باجير": "litecli.main.LiteCli.configure_pager",
    "ليتيكلي_مين_ليت_كلي_كونيكت": "litecli.main.LiteCli.connect",
    "ليتيكلي_مين_ليت_كلي_هاندل_يديتور_كوماند": "litecli.main.LiteCli.handle_editor_command",
    "ليتيكلي_مين_ليت_كلي_يتشو": "litecli.main.LiteCli.echo",
    "ليتيكلي_مين_ليت_كلي_يكسيكوت_فروم_ملف": "litecli.main.LiteCli.execute_from_file",
    "ليتيكلي_مين_ليت_كلي_ينيتياليز_تسجيل": "litecli.main.LiteCli.initialize_logging",
    "ليتيكلي_مين_نيد_كومبليتيون_ريسيت": "litecli.main.need_completion_reset",
    "ليتيكلي_مين_نيد_كومبليتيون_ريفريش": "litecli.main.need_completion_refresh",
    "ليتيكلي_مين_هل_سيليكت": "litecli.main.is_select",
    "ليتيكلي_مين_هل_موتاتينج": "litecli.main.is_mutating",
}

LITECLI_CONSTS = {
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_RAW_QUERY": "litecli.packages.special.dbcommands.RAW_QUERY",
    "ليتيكلي_باكاجيس_سبيسيال_دبكوماندس_بارسيد_QUERY": "litecli.packages.special.dbcommands.PARSED_QUERY",
    "ليتيكلي_باكاجيس_سبيسيال_لم_LLM_CLI_يمبورتيد": "litecli.packages.special.llm.LLM_CLI_IMPORTED",
    "ليتيكلي_باكاجيس_سبيسيال_لم_LLM_تيمبلات_NAME": "litecli.packages.special.llm.LLM_TEMPLATE_NAME",
    "ليتيكلي_باكاجيس_سبيسيال_لم_LLM_يمبورتيد": "litecli.packages.special.llm.LLM_IMPORTED",
    "ليتيكلي_باكاجيس_سبيسيال_لم_NEED_ديبيندينسيس": "litecli.packages.special.llm.NEED_DEPENDENCIES",
    "ليتيكلي_باكاجيس_سبيسيال_لم_USAGE": "litecli.packages.special.llm.USAGE",
    "ليتيكلي_باكاجيس_سبيسيال_لم_برومبت": "litecli.packages.special.llm.PROMPT",
    "ليتيكلي_باكاجيس_سبيسيال_مين_LLM_يمبورتيد": "litecli.packages.special.main.LLM_IMPORTED",
    "ليتيكلي_باكاجيس_سبيسيال_مين_NO_QUERY": "litecli.packages.special.main.NO_QUERY",
    "ليتيكلي_باكاجيس_سبيسيال_مين_RAW_QUERY": "litecli.packages.special.main.RAW_QUERY",
    "ليتيكلي_باكاجيس_سبيسيال_مين_بارسيد_QUERY": "litecli.packages.special.main.PARSED_QUERY",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_NO_QUERY": "litecli.packages.special.iocommands.NO_QUERY",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_PAGER_ينابليد": "litecli.packages.special.iocommands.PAGER_ENABLED",
    "ليتيكلي_باكاجيس_سبيسيال_يوكوماندس_بارسيد_QUERY": "litecli.packages.special.iocommands.PARSED_QUERY",
    "ليتيكلي_كليبوفير_افتراضي_بوفير": "litecli.clibuffer.DEFAULT_BUFFER",
    "ليتيكلي_مين_NO_QUERY": "litecli.main.NO_QUERY",
    "ليتيكلي_مين_افتراضي_بوفير": "litecli.main.DEFAULT_BUFFER",
    "ليتيكلي_مين_باكاج_ROOT": "litecli.main.PACKAGE_ROOT",
}

IMPORT_MODULES = ['litecli', 'litecli.clibuffer', 'litecli.clistyle', 'litecli.clitoolbar', 'litecli.completion_refresher', 'litecli.config', 'litecli.key_bindings', 'litecli.lexer', 'litecli.main', 'litecli.packages.completion_engine', 'litecli.packages.filepaths', 'litecli.packages.parseutils', 'litecli.packages.prompt_utils', 'litecli.packages.special', 'litecli.packages.special.dbcommands', 'litecli.packages.special.favoritequeries', 'litecli.packages.special.iocommands', 'litecli.packages.special.llm', 'litecli.packages.special.main', 'litecli.packages.special.types', 'litecli.packages.special.utils', 'litecli.sqlcompleter', 'litecli.sqlexecute']
IMPORT_CHECK = r"(?<![\w.])(?:litecli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LITECLI_HELP = [
    "# litecli - مكتبة litecli للغة APL",
]

_LITECLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _litecli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LITECLI_CONSTS:
        return LITECLI_CONSTS[word]
    if word in LITECLI_FUNCS:
        return LITECLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LITECLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LITECLI_TOKEN.sub(_litecli_replace, text)
