"""مولّد تلقائياً — مكتبة deltalake لـ APL.

جداول دلتا ليك للبيانات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية deltalake، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DELTALAKE_FUNCS = {
    "دلتا_ليك_تابل_بروتوكول_فيرسيونس": "deltalake.table.ProtocolVersions",
    "دلتا_ليك_تابل_تابل_التيرير": "deltalake.table.TableAlterer",
    "دلتا_ليك_تابل_تابل_التيرير_أسقط_كولومن_نوت_نول": "deltalake.table.TableAlterer.drop_column_not_null",
    "دلتا_ليك_تابل_تابل_التيرير_أسقط_كونسترينت": "deltalake.table.TableAlterer.drop_constraint",
    "دلتا_ليك_تابل_تابل_التيرير_أضف_فيتور": "deltalake.table.TableAlterer.add_feature",
    "دلتا_ليك_تابل_تابل_التيرير_أضف_كولومنس": "deltalake.table.TableAlterer.add_columns",
    "دلتا_ليك_تابل_تابل_التيرير_أضف_كونسترينت": "deltalake.table.TableAlterer.add_constraint",
    "دلتا_ليك_تابل_تابل_التيرير_ضبط_تابل_اسم": "deltalake.table.TableAlterer.set_table_name",
    "دلتا_ليك_تابل_تابل_التيرير_ضبط_تابل_بروبيرتيس": "deltalake.table.TableAlterer.set_table_properties",
    "دلتا_ليك_تابل_تابل_التيرير_ضبط_تابل_ديسكريبتيون": "deltalake.table.TableAlterer.set_table_description",
    "دلتا_ليك_تابل_تابل_التيرير_ضبط_كولومن_ميتاداتا": "deltalake.table.TableAlterer.set_column_metadata",
    "دلتا_ليك_تابل_تابل_بروبيرتي": "deltalake.table.TableProperty",
    "دلتا_ليك_تابل_تابل_ميرجير": "deltalake.table.TableMerger",
    "دلتا_ليك_تابل_تابل_ميرجير_وهين_ماتشيد_احذف": "deltalake.table.TableMerger.when_matched_delete",
    "دلتا_ليك_تابل_تابل_ميرجير_وهين_ماتشيد_حدّث": "deltalake.table.TableMerger.when_matched_update",
    "دلتا_ليك_تابل_تابل_ميرجير_وهين_ماتشيد_حدّث_كل": "deltalake.table.TableMerger.when_matched_update_all",
    "دلتا_ليك_تابل_تابل_ميرجير_وهين_نوت_ماتشيد_أدرج": "deltalake.table.TableMerger.when_not_matched_insert",
    "دلتا_ليك_تابل_تابل_ميرجير_وهين_نوت_ماتشيد_أدرج_كل": "deltalake.table.TableMerger.when_not_matched_insert_all",
    "دلتا_ليك_تابل_تابل_ميرجير_وهين_نوت_ماتشيد_حسب_ساورك_احذف": "deltalake.table.TableMerger.when_not_matched_by_source_delete",
    "دلتا_ليك_تابل_تابل_ميرجير_وهين_نوت_ماتشيد_حسب_ساورك_حدّث": "deltalake.table.TableMerger.when_not_matched_by_source_update",
    "دلتا_ليك_تابل_تابل_ميرجير_يكسيكوت": "deltalake.table.TableMerger.execute",
    "دلتا_ليك_تابل_تابل_وبتيميزير": "deltalake.table.TableOptimizer",
    "دلتا_ليك_تابل_تابل_وبتيميزير_ز_وردير": "deltalake.table.TableOptimizer.z_order",
    "دلتا_ليك_تابل_تابل_وبتيميزير_كومباكت": "deltalake.table.TableOptimizer.compact",
    "دلتا_ليك_تابل_فرق_تابل": "deltalake.table.DeltaTable",
    "دلتا_ليك_تابل_فرق_تابل_إعداد": "deltalake.table.DeltaTableConfig",
    "دلتا_ليك_تابل_فرق_تابل_إلى_بانداس": "deltalake.table.DeltaTable.to_pandas",
    "دلتا_ليك_تابل_فرق_تابل_إلى_بيارو_تابل": "deltalake.table.DeltaTable.to_pyarrow_table",
    "دلتا_ليك_تابل_فرق_تابل_إلى_بيارو_داتاسيت": "deltalake.table.DeltaTable.to_pyarrow_dataset",
    "دلتا_ليك_تابل_فرق_تابل_إنشاء": "deltalake.table.DeltaTable.create",
    "دلتا_ليك_تابل_فرق_تابل_إنشاء_اكتب_ترانساكتيون": "deltalake.table.DeltaTable.create_write_transaction",
    "دلتا_ليك_تابل_فرق_تابل_إنشاء_تشيكبوينت": "deltalake.table.DeltaTable.create_checkpoint",
    "دلتا_ليك_تابل_فرق_تابل_احذف": "deltalake.table.DeltaTable.delete",
    "دلتا_ليك_تابل_فرق_تابل_بارتيتيونس": "deltalake.table.DeltaTable.partitions",
    "دلتا_ليك_تابل_فرق_تابل_بروتوكول": "deltalake.table.DeltaTable.protocol",
    "دلتا_ليك_تابل_فرق_تابل_ترانساكتيون_فيرسيون": "deltalake.table.DeltaTable.transaction_version",
    "دلتا_ليك_تابل_فرق_تابل_جلب_أضف_اكتيونس": "deltalake.table.DeltaTable.get_add_actions",
    "دلتا_ليك_تابل_فرق_تابل_جينيرات": "deltalake.table.DeltaTable.generate",
    "دلتا_ليك_تابل_فرق_تابل_حدّث": "deltalake.table.DeltaTable.update",
    "دلتا_ليك_تابل_فرق_تابل_حدّث_ينكريمينتال": "deltalake.table.DeltaTable.update_incremental",
    "دلتا_ليك_تابل_فرق_تابل_حمّل_اس_فيرسيون": "deltalake.table.DeltaTable.load_as_version",
    "دلتا_ليك_تابل_فرق_تابل_حمّل_كدف": "deltalake.table.DeltaTable.load_cdf",
    "دلتا_ليك_تابل_فرق_تابل_ديليتيون_فيكتورس": "deltalake.table.DeltaTable.deletion_vectors",
    "دلتا_ليك_تابل_فرق_تابل_ريبير": "deltalake.table.DeltaTable.repair",
    "دلتا_ليك_تابل_فرق_تابل_ريستور": "deltalake.table.DeltaTable.restore",
    "دلتا_ليك_تابل_فرق_تابل_ستشيما": "deltalake.table.DeltaTable.schema",
    "دلتا_ليك_تابل_فرق_تابل_سكان": "deltalake.table.DeltaTable.scan",
    "دلتا_ليك_تابل_فرق_تابل_عدد": "deltalake.table.DeltaTable.count",
    "دلتا_ليك_تابل_فرق_تابل_فاكوم": "deltalake.table.DeltaTable.vacuum",
    "دلتا_ليك_تابل_فرق_تابل_فيرسيون": "deltalake.table.DeltaTable.version",
    "دلتا_ليك_تابل_فرق_تابل_كلينوب_ميتاداتا": "deltalake.table.DeltaTable.cleanup_metadata",
    "دلتا_ليك_تابل_فرق_تابل_كومباكت_لوجس": "deltalake.table.DeltaTable.compact_logs",
    "دلتا_ليك_تابل_فرق_تابل_ملف_وريس": "deltalake.table.DeltaTable.file_uris",
    "دلتا_ليك_تابل_فرق_تابل_ميتاداتا": "deltalake.table.DeltaTable.metadata",
    "دلتا_ليك_تابل_فرق_تابل_ميرج": "deltalake.table.DeltaTable.merge",
    "دلتا_ليك_تابل_فرق_تابل_هل_ديلتاتابل": "deltalake.table.DeltaTable.is_deltatable",
    "دلتا_ليك_تابل_فرق_تابل_هيستوري": "deltalake.table.DeltaTable.history",
    "دلتا_ليك_تابل_ميتاداتا": "deltalake.table.Metadata",
    "دلتا_ليك_ترانساكتيون_أضف_اكتيون": "deltalake.transaction.AddAction",
    "دلتا_ليك_ترانساكتيون_إنشاء_تابل_ويث_أضف_اكتيونس": "deltalake.transaction.create_table_with_add_actions",
    "دلتا_ليك_ترانساكتيون_بوست_كوميت_هوك_بروبيرتيس": "deltalake.transaction.PostCommitHookProperties",
    "دلتا_ليك_ترانساكتيون_كوميت_بروبيرتيس": "deltalake.transaction.CommitProperties",
    "دلتا_ليك_فس_فس_هاندلير_فرق_ستوراج_هاندلير": "deltalake.fs.fs_handler.DeltaStorageHandler",
    "دلتا_ليك_فس_فس_هاندلير_فرق_ستوراج_هاندلير_افتح_ألحق_تدفق": "deltalake.fs.fs_handler.DeltaStorageHandler.open_append_stream",
    "دلتا_ليك_فس_فس_هاندلير_فرق_ستوراج_هاندلير_افتح_اوتبوت_تدفق": "deltalake.fs.fs_handler.DeltaStorageHandler.open_output_stream",
    "دلتا_ليك_فس_فس_هاندلير_فرق_ستوراج_هاندلير_افتح_ينبوت_تدفق": "deltalake.fs.fs_handler.DeltaStorageHandler.open_input_stream",
    "دلتا_ليك_فس_فس_هاندلير_فرق_ستوراج_هاندلير_افتح_ينبوت_ملف": "deltalake.fs.fs_handler.DeltaStorageHandler.open_input_file",
    "دلتا_ليك_كويري_كويري_بويلدير": "deltalake.query.QueryBuilder",
    "دلتا_ليك_كويري_كويري_بويلدير_ريجيستير": "deltalake.query.QueryBuilder.register",
    "دلتا_ليك_كويري_كويري_بويلدير_يكسيكوت": "deltalake.query.QueryBuilder.execute",
    "دلتا_ليك_وارنينجس_يكسبيريمينتال_وارنينج": "deltalake.warnings.ExperimentalWarning",
    "دلتا_ليك_وريتير_بروبيرتيس_بلوم_صفّي_بروبيرتيس": "deltalake.writer.properties.BloomFilterProperties",
    "دلتا_ليك_وريتير_بروبيرتيس_كولومن_بروبيرتيس": "deltalake.writer.properties.ColumnProperties",
    "دلتا_ليك_وريتير_بروبيرتيس_كومبريسيون": "deltalake.writer.properties.Compression",
    "دلتا_ليك_وريتير_بروبيرتيس_كومبريسيون_تشيك_فاليد_ليفيل": "deltalake.writer.properties.Compression.check_valid_level",
    "دلتا_ليك_وريتير_بروبيرتيس_كومبريسيون_جلب_افتراضي_ليفيل": "deltalake.writer.properties.Compression.get_default_level",
    "دلتا_ليك_وريتير_بروبيرتيس_كومبريسيون_جلب_ليفيل_مدى": "deltalake.writer.properties.Compression.get_level_range",
    "دلتا_ليك_وريتير_بروبيرتيس_كومبريسيون_فروم_نص": "deltalake.writer.properties.Compression.from_str",
    "دلتا_ليك_وريتير_بروبيرتيس_وريتير_بروبيرتيس": "deltalake.writer.properties.WriterProperties",
    "دلتا_ليك_وريتير_بروبيرتيس_ينكودينج": "deltalake.writer.properties.Encoding",
    "دلتا_ليك_وريتير_بروبيرتيس_ينكودينج_فروم_نص": "deltalake.writer.properties.Encoding.from_str",
    "دلتا_ليك_وريتير_كونفيرت_إلى_كونفيرت_إلى_ديلتالاك": "deltalake.writer.convert_to.convert_to_deltalake",
    "دلتا_ليك_وريتير_وريتير_اكتب_ديلتالاك": "deltalake.writer.writer.write_deltalake",
    "دلتا_ليك_ينابل_نانوسيكوند_تيميستامبس": "deltalake.enable_nanosecond_timestamps",
    "دلتا_ليك_ينيت_تراسينج": "deltalake.init_tracing",
}

DELTALAKE_CONSTS = {
    "دلتا_ليك_تابل_FSCK_ميتريكس_FILES_ريموفيد_LABEL": "deltalake.table.FSCK_METRICS_FILES_REMOVED_LABEL",
    "دلتا_ليك_تابل_MAX_سوبورتيد_بيارو_وريتير_فيرسيون": "deltalake.table.MAX_SUPPORTED_PYARROW_WRITER_VERSION",
    "دلتا_ليك_تابل_MAX_سوبورتيد_ريدير_فيرسيون": "deltalake.table.MAX_SUPPORTED_READER_VERSION",
    "دلتا_ليك_تابل_NOT_سوبورتيد_ريدير_فيرسيون": "deltalake.table.NOT_SUPPORTED_READER_VERSION",
    "دلتا_ليك_تابل_TYPE_تشيكينج": "deltalake.table.TYPE_CHECKING",
    "دلتا_ليك_تابل_تابل_بروبيرتي_AUTO_وبتيميز_AUTO_كومباكت": "deltalake.table.TableProperty.AUTO_OPTIMIZE_AUTO_COMPACT",
    "دلتا_ليك_تابل_تابل_بروبيرتي_AUTO_وبتيميز_وبتيميز_WRITE": "deltalake.table.TableProperty.AUTO_OPTIMIZE_OPTIMIZE_WRITE",
    "دلتا_ليك_تابل_تابل_بروبيرتي_DATA_سكيبينج_NUM_ينديكسيد_COLS": "deltalake.table.TableProperty.DATA_SKIPPING_NUM_INDEXED_COLS",
    "دلتا_ليك_تابل_تابل_بروبيرتي_DATA_سكيبينج_STATS_كولومنس": "deltalake.table.TableProperty.DATA_SKIPPING_STATS_COLUMNS",
    "دلتا_ليك_تابل_تابل_بروبيرتي_LOG_ريتينتيون_دوراتيون": "deltalake.table.TableProperty.LOG_RETENTION_DURATION",
    "دلتا_ليك_تابل_تابل_بروبيرتي_MIN_ريدير_فيرسيون": "deltalake.table.TableProperty.MIN_READER_VERSION",
    "دلتا_ليك_تابل_تابل_بروبيرتي_MIN_وريتير_فيرسيون": "deltalake.table.TableProperty.MIN_WRITER_VERSION",
    "دلتا_ليك_تابل_تابل_بروبيرتي_SET_ترانساكتيون_ريتينتيون_دوراتيون": "deltalake.table.TableProperty.SET_TRANSACTION_RETENTION_DURATION",
    "دلتا_ليك_تابل_تابل_بروبيرتي_TUNE_FILE_SIZES_FOR_ريوريتيس": "deltalake.table.TableProperty.TUNE_FILE_SIZES_FOR_REWRITES",
    "دلتا_ليك_تابل_تابل_بروبيرتي_ألحق_ONLY": "deltalake.table.TableProperty.APPEND_ONLY",
    "دلتا_ليك_تابل_تابل_بروبيرتي_تارجيت_FILE_SIZE": "deltalake.table.TableProperty.TARGET_FILE_SIZE",
    "دلتا_ليك_تابل_تابل_بروبيرتي_تشيكبوينت_USE_RUN_طول_ينكودينج": "deltalake.table.TableProperty.CHECKPOINT_USE_RUN_LENGTH_ENCODING",
    "دلتا_ليك_تابل_تابل_بروبيرتي_تشيكبوينت_WRITE_STATS_AS_JSON": "deltalake.table.TableProperty.CHECKPOINT_WRITE_STATS_AS_JSON",
    "دلتا_ليك_تابل_تابل_بروبيرتي_تشيكبوينت_WRITE_STATS_AS_ستروكت": "deltalake.table.TableProperty.CHECKPOINT_WRITE_STATS_AS_STRUCT",
    "دلتا_ليك_تابل_تابل_بروبيرتي_تشيكبوينت_بوليسي": "deltalake.table.TableProperty.CHECKPOINT_POLICY",
    "دلتا_ليك_تابل_تابل_بروبيرتي_تشيكبوينت_ينتيرفال": "deltalake.table.TableProperty.CHECKPOINT_INTERVAL",
    "دلتا_ليك_تابل_تابل_بروبيرتي_ديليتيد_FILE_ريتينتيون_دوراتيون": "deltalake.table.TableProperty.DELETED_FILE_RETENTION_DURATION",
    "دلتا_ليك_تابل_تابل_بروبيرتي_راندوميز_FILE_بريفيكسيس": "deltalake.table.TableProperty.RANDOMIZE_FILE_PREFIXES",
    "دلتا_ليك_تابل_تابل_بروبيرتي_عشوائي_بريفيكس_طول": "deltalake.table.TableProperty.RANDOM_PREFIX_LENGTH",
    "دلتا_ليك_تابل_تابل_بروبيرتي_كولومن_مابينج_MODE": "deltalake.table.TableProperty.COLUMN_MAPPING_MODE",
    "دلتا_ليك_تابل_تابل_بروبيرتي_يسولاتيون_LEVEL": "deltalake.table.TableProperty.ISOLATION_LEVEL",
    "دلتا_ليك_تابل_تابل_بروبيرتي_ينابل_تشانج_DATA_FEED": "deltalake.table.TableProperty.ENABLE_CHANGE_DATA_FEED",
    "دلتا_ليك_تابل_تابل_بروبيرتي_ينابل_ديليتيون_فيكتورس": "deltalake.table.TableProperty.ENABLE_DELETION_VECTORS",
    "دلتا_ليك_تابل_تابل_بروبيرتي_ينابل_منتهي_LOG_كلينوب": "deltalake.table.TableProperty.ENABLE_EXPIRED_LOG_CLEANUP",
    "دلتا_ليك_فس_فس_هاندلير_بيارو_افيلابل": "deltalake.fs.fs_handler.PYARROW_AVAILABLE",
    "دلتا_ليك_وريتير_كونفيرت_إلى_TYPE_تشيكينج": "deltalake.writer.convert_to.TYPE_CHECKING",
    "دلتا_ليك_وريتير_وريتير_TYPE_تشيكينج": "deltalake.writer.writer.TYPE_CHECKING",
}

IMPORT_MODULES = ['deltalake', 'deltalake.fs.fs_handler', 'deltalake.query', 'deltalake.table', 'deltalake.transaction', 'deltalake.warnings', 'deltalake.writer.convert_to', 'deltalake.writer.properties', 'deltalake.writer.writer']
IMPORT_CHECK = r"(?<![\w.])(?:deltalake)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DELTALAKE_HELP = [
    "# deltalake - جداول دلتا ليك للبيانات",
]

_DELTALAKE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _deltalake_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DELTALAKE_CONSTS:
        return DELTALAKE_CONSTS[word]
    if word in DELTALAKE_FUNCS:
        return DELTALAKE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DELTALAKE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DELTALAKE_TOKEN.sub(_deltalake_replace, text)
