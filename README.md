# مكتبة deltalake للغة APL

جداول دلتا ليك للبيانات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `deltalake`.

## التثبيت

```
عمار مكتبة تحميل deltalake
```

أو من داخل مشروعك:

```apl
استورد deltalake
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `deltalake`، فلازم تكون متسطبة:

```
pip install deltalake
```

## الكلمات اللي بتضيفها

**117 عنصراً عربياً** (الدوال: 85، الثوابت: 32).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دلتا_ليك_تابل_بروتوكول_فيرسيونس` | `deltalake.table.ProtocolVersions` | دالة |
| `دلتا_ليك_تابل_تابل_التيرير` | `deltalake.table.TableAlterer` | دالة |
| `دلتا_ليك_تابل_تابل_التيرير_أسقط_كولومن_نوت_نول` | `deltalake.table.TableAlterer.drop_column_not_null` | دالة |
| `دلتا_ليك_تابل_تابل_التيرير_أسقط_كونسترينت` | `deltalake.table.TableAlterer.drop_constraint` | دالة |
| `دلتا_ليك_تابل_تابل_التيرير_أضف_فيتور` | `deltalake.table.TableAlterer.add_feature` | دالة |
| `دلتا_ليك_تابل_تابل_التيرير_أضف_كولومنس` | `deltalake.table.TableAlterer.add_columns` | دالة |
| `دلتا_ليك_تابل_تابل_التيرير_أضف_كونسترينت` | `deltalake.table.TableAlterer.add_constraint` | دالة |
| `دلتا_ليك_تابل_تابل_التيرير_ضبط_تابل_اسم` | `deltalake.table.TableAlterer.set_table_name` | دالة |
| `دلتا_ليك_تابل_تابل_التيرير_ضبط_تابل_بروبيرتيس` | `deltalake.table.TableAlterer.set_table_properties` | دالة |
| `دلتا_ليك_تابل_تابل_التيرير_ضبط_تابل_ديسكريبتيون` | `deltalake.table.TableAlterer.set_table_description` | دالة |
| `دلتا_ليك_تابل_تابل_التيرير_ضبط_كولومن_ميتاداتا` | `deltalake.table.TableAlterer.set_column_metadata` | دالة |
| `دلتا_ليك_تابل_تابل_بروبيرتي` | `deltalake.table.TableProperty` | دالة |
| `دلتا_ليك_تابل_تابل_ميرجير` | `deltalake.table.TableMerger` | دالة |
| `دلتا_ليك_تابل_تابل_ميرجير_وهين_ماتشيد_احذف` | `deltalake.table.TableMerger.when_matched_delete` | دالة |
| `دلتا_ليك_تابل_تابل_ميرجير_وهين_ماتشيد_حدّث` | `deltalake.table.TableMerger.when_matched_update` | دالة |
| `دلتا_ليك_تابل_تابل_ميرجير_وهين_ماتشيد_حدّث_كل` | `deltalake.table.TableMerger.when_matched_update_all` | دالة |
| `دلتا_ليك_تابل_تابل_ميرجير_وهين_نوت_ماتشيد_أدرج` | `deltalake.table.TableMerger.when_not_matched_insert` | دالة |
| `دلتا_ليك_تابل_تابل_ميرجير_وهين_نوت_ماتشيد_أدرج_كل` | `deltalake.table.TableMerger.when_not_matched_insert_all` | دالة |
| `دلتا_ليك_تابل_تابل_ميرجير_وهين_نوت_ماتشيد_حسب_ساورك_احذف` | `deltalake.table.TableMerger.when_not_matched_by_source_delete` | دالة |
| `دلتا_ليك_تابل_تابل_ميرجير_وهين_نوت_ماتشيد_حسب_ساورك_حدّث` | `deltalake.table.TableMerger.when_not_matched_by_source_update` | دالة |
| `دلتا_ليك_تابل_تابل_ميرجير_يكسيكوت` | `deltalake.table.TableMerger.execute` | دالة |
| `دلتا_ليك_تابل_تابل_وبتيميزير` | `deltalake.table.TableOptimizer` | دالة |
| `دلتا_ليك_تابل_تابل_وبتيميزير_ز_وردير` | `deltalake.table.TableOptimizer.z_order` | دالة |
| `دلتا_ليك_تابل_تابل_وبتيميزير_كومباكت` | `deltalake.table.TableOptimizer.compact` | دالة |
| `دلتا_ليك_تابل_فرق_تابل` | `deltalake.table.DeltaTable` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_إعداد` | `deltalake.table.DeltaTableConfig` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_إلى_بانداس` | `deltalake.table.DeltaTable.to_pandas` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_إلى_بيارو_تابل` | `deltalake.table.DeltaTable.to_pyarrow_table` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_إلى_بيارو_داتاسيت` | `deltalake.table.DeltaTable.to_pyarrow_dataset` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_إنشاء` | `deltalake.table.DeltaTable.create` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_إنشاء_اكتب_ترانساكتيون` | `deltalake.table.DeltaTable.create_write_transaction` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_إنشاء_تشيكبوينت` | `deltalake.table.DeltaTable.create_checkpoint` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_احذف` | `deltalake.table.DeltaTable.delete` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_بارتيتيونس` | `deltalake.table.DeltaTable.partitions` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_بروتوكول` | `deltalake.table.DeltaTable.protocol` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_ترانساكتيون_فيرسيون` | `deltalake.table.DeltaTable.transaction_version` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_جلب_أضف_اكتيونس` | `deltalake.table.DeltaTable.get_add_actions` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_جينيرات` | `deltalake.table.DeltaTable.generate` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_حدّث` | `deltalake.table.DeltaTable.update` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_حدّث_ينكريمينتال` | `deltalake.table.DeltaTable.update_incremental` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_حمّل_اس_فيرسيون` | `deltalake.table.DeltaTable.load_as_version` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_حمّل_كدف` | `deltalake.table.DeltaTable.load_cdf` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_ديليتيون_فيكتورس` | `deltalake.table.DeltaTable.deletion_vectors` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_ريبير` | `deltalake.table.DeltaTable.repair` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_ريستور` | `deltalake.table.DeltaTable.restore` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_ستشيما` | `deltalake.table.DeltaTable.schema` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_سكان` | `deltalake.table.DeltaTable.scan` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_عدد` | `deltalake.table.DeltaTable.count` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_فاكوم` | `deltalake.table.DeltaTable.vacuum` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_فيرسيون` | `deltalake.table.DeltaTable.version` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_كلينوب_ميتاداتا` | `deltalake.table.DeltaTable.cleanup_metadata` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_كومباكت_لوجس` | `deltalake.table.DeltaTable.compact_logs` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_ملف_وريس` | `deltalake.table.DeltaTable.file_uris` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_ميتاداتا` | `deltalake.table.DeltaTable.metadata` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_ميرج` | `deltalake.table.DeltaTable.merge` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_هل_ديلتاتابل` | `deltalake.table.DeltaTable.is_deltatable` | دالة |
| `دلتا_ليك_تابل_فرق_تابل_هيستوري` | `deltalake.table.DeltaTable.history` | دالة |
| `دلتا_ليك_تابل_ميتاداتا` | `deltalake.table.Metadata` | دالة |
| `دلتا_ليك_ترانساكتيون_أضف_اكتيون` | `deltalake.transaction.AddAction` | دالة |
| `دلتا_ليك_ترانساكتيون_إنشاء_تابل_ويث_أضف_اكتيونس` | `deltalake.transaction.create_table_with_add_actions` | دالة |
| `دلتا_ليك_ترانساكتيون_بوست_كوميت_هوك_بروبيرتيس` | `deltalake.transaction.PostCommitHookProperties` | دالة |
| `دلتا_ليك_ترانساكتيون_كوميت_بروبيرتيس` | `deltalake.transaction.CommitProperties` | دالة |
| `دلتا_ليك_فس_فس_هاندلير_فرق_ستوراج_هاندلير` | `deltalake.fs.fs_handler.DeltaStorageHandler` | دالة |
| `دلتا_ليك_فس_فس_هاندلير_فرق_ستوراج_هاندلير_افتح_ألحق_تدفق` | `deltalake.fs.fs_handler.DeltaStorageHandler.open_append_stream` | دالة |
| `دلتا_ليك_فس_فس_هاندلير_فرق_ستوراج_هاندلير_افتح_اوتبوت_تدفق` | `deltalake.fs.fs_handler.DeltaStorageHandler.open_output_stream` | دالة |
| `دلتا_ليك_فس_فس_هاندلير_فرق_ستوراج_هاندلير_افتح_ينبوت_تدفق` | `deltalake.fs.fs_handler.DeltaStorageHandler.open_input_stream` | دالة |
| `دلتا_ليك_فس_فس_هاندلير_فرق_ستوراج_هاندلير_افتح_ينبوت_ملف` | `deltalake.fs.fs_handler.DeltaStorageHandler.open_input_file` | دالة |
| `دلتا_ليك_كويري_كويري_بويلدير` | `deltalake.query.QueryBuilder` | دالة |
| `دلتا_ليك_كويري_كويري_بويلدير_ريجيستير` | `deltalake.query.QueryBuilder.register` | دالة |
| `دلتا_ليك_كويري_كويري_بويلدير_يكسيكوت` | `deltalake.query.QueryBuilder.execute` | دالة |
| `دلتا_ليك_وارنينجس_يكسبيريمينتال_وارنينج` | `deltalake.warnings.ExperimentalWarning` | دالة |
| `دلتا_ليك_وريتير_بروبيرتيس_بلوم_صفّي_بروبيرتيس` | `deltalake.writer.properties.BloomFilterProperties` | دالة |
| `دلتا_ليك_وريتير_بروبيرتيس_كولومن_بروبيرتيس` | `deltalake.writer.properties.ColumnProperties` | دالة |
| `دلتا_ليك_وريتير_بروبيرتيس_كومبريسيون` | `deltalake.writer.properties.Compression` | دالة |
| `دلتا_ليك_وريتير_بروبيرتيس_كومبريسيون_تشيك_فاليد_ليفيل` | `deltalake.writer.properties.Compression.check_valid_level` | دالة |
| `دلتا_ليك_وريتير_بروبيرتيس_كومبريسيون_جلب_افتراضي_ليفيل` | `deltalake.writer.properties.Compression.get_default_level` | دالة |
| `دلتا_ليك_وريتير_بروبيرتيس_كومبريسيون_جلب_ليفيل_مدى` | `deltalake.writer.properties.Compression.get_level_range` | دالة |
| `دلتا_ليك_وريتير_بروبيرتيس_كومبريسيون_فروم_نص` | `deltalake.writer.properties.Compression.from_str` | دالة |
| `دلتا_ليك_وريتير_بروبيرتيس_وريتير_بروبيرتيس` | `deltalake.writer.properties.WriterProperties` | دالة |
| `دلتا_ليك_وريتير_بروبيرتيس_ينكودينج` | `deltalake.writer.properties.Encoding` | دالة |
| `دلتا_ليك_وريتير_بروبيرتيس_ينكودينج_فروم_نص` | `deltalake.writer.properties.Encoding.from_str` | دالة |
| `دلتا_ليك_وريتير_كونفيرت_إلى_كونفيرت_إلى_ديلتالاك` | `deltalake.writer.convert_to.convert_to_deltalake` | دالة |
| `دلتا_ليك_وريتير_وريتير_اكتب_ديلتالاك` | `deltalake.writer.writer.write_deltalake` | دالة |
| `دلتا_ليك_ينابل_نانوسيكوند_تيميستامبس` | `deltalake.enable_nanosecond_timestamps` | دالة |
| `دلتا_ليك_ينيت_تراسينج` | `deltalake.init_tracing` | دالة |
| `دلتا_ليك_تابل_FSCK_ميتريكس_FILES_ريموفيد_LABEL` | `deltalake.table.FSCK_METRICS_FILES_REMOVED_LABEL` | ثابت |
| `دلتا_ليك_تابل_MAX_سوبورتيد_بيارو_وريتير_فيرسيون` | `deltalake.table.MAX_SUPPORTED_PYARROW_WRITER_VERSION` | ثابت |
| `دلتا_ليك_تابل_MAX_سوبورتيد_ريدير_فيرسيون` | `deltalake.table.MAX_SUPPORTED_READER_VERSION` | ثابت |
| `دلتا_ليك_تابل_NOT_سوبورتيد_ريدير_فيرسيون` | `deltalake.table.NOT_SUPPORTED_READER_VERSION` | ثابت |
| `دلتا_ليك_تابل_TYPE_تشيكينج` | `deltalake.table.TYPE_CHECKING` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_AUTO_وبتيميز_AUTO_كومباكت` | `deltalake.table.TableProperty.AUTO_OPTIMIZE_AUTO_COMPACT` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_AUTO_وبتيميز_وبتيميز_WRITE` | `deltalake.table.TableProperty.AUTO_OPTIMIZE_OPTIMIZE_WRITE` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_DATA_سكيبينج_NUM_ينديكسيد_COLS` | `deltalake.table.TableProperty.DATA_SKIPPING_NUM_INDEXED_COLS` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_DATA_سكيبينج_STATS_كولومنس` | `deltalake.table.TableProperty.DATA_SKIPPING_STATS_COLUMNS` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_LOG_ريتينتيون_دوراتيون` | `deltalake.table.TableProperty.LOG_RETENTION_DURATION` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_MIN_ريدير_فيرسيون` | `deltalake.table.TableProperty.MIN_READER_VERSION` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_MIN_وريتير_فيرسيون` | `deltalake.table.TableProperty.MIN_WRITER_VERSION` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_SET_ترانساكتيون_ريتينتيون_دوراتيون` | `deltalake.table.TableProperty.SET_TRANSACTION_RETENTION_DURATION` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_TUNE_FILE_SIZES_FOR_ريوريتيس` | `deltalake.table.TableProperty.TUNE_FILE_SIZES_FOR_REWRITES` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_ألحق_ONLY` | `deltalake.table.TableProperty.APPEND_ONLY` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_تارجيت_FILE_SIZE` | `deltalake.table.TableProperty.TARGET_FILE_SIZE` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_تشيكبوينت_USE_RUN_طول_ينكودينج` | `deltalake.table.TableProperty.CHECKPOINT_USE_RUN_LENGTH_ENCODING` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_تشيكبوينت_WRITE_STATS_AS_JSON` | `deltalake.table.TableProperty.CHECKPOINT_WRITE_STATS_AS_JSON` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_تشيكبوينت_WRITE_STATS_AS_ستروكت` | `deltalake.table.TableProperty.CHECKPOINT_WRITE_STATS_AS_STRUCT` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_تشيكبوينت_بوليسي` | `deltalake.table.TableProperty.CHECKPOINT_POLICY` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_تشيكبوينت_ينتيرفال` | `deltalake.table.TableProperty.CHECKPOINT_INTERVAL` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_ديليتيد_FILE_ريتينتيون_دوراتيون` | `deltalake.table.TableProperty.DELETED_FILE_RETENTION_DURATION` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_راندوميز_FILE_بريفيكسيس` | `deltalake.table.TableProperty.RANDOMIZE_FILE_PREFIXES` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_عشوائي_بريفيكس_طول` | `deltalake.table.TableProperty.RANDOM_PREFIX_LENGTH` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_كولومن_مابينج_MODE` | `deltalake.table.TableProperty.COLUMN_MAPPING_MODE` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_يسولاتيون_LEVEL` | `deltalake.table.TableProperty.ISOLATION_LEVEL` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_ينابل_تشانج_DATA_FEED` | `deltalake.table.TableProperty.ENABLE_CHANGE_DATA_FEED` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_ينابل_ديليتيون_فيكتورس` | `deltalake.table.TableProperty.ENABLE_DELETION_VECTORS` | ثابت |
| `دلتا_ليك_تابل_تابل_بروبيرتي_ينابل_منتهي_LOG_كلينوب` | `deltalake.table.TableProperty.ENABLE_EXPIRED_LOG_CLEANUP` | ثابت |
| `دلتا_ليك_فس_فس_هاندلير_بيارو_افيلابل` | `deltalake.fs.fs_handler.PYARROW_AVAILABLE` | ثابت |
| `دلتا_ليك_وريتير_كونفيرت_إلى_TYPE_تشيكينج` | `deltalake.writer.convert_to.TYPE_CHECKING` | ثابت |
| `دلتا_ليك_وريتير_وريتير_TYPE_تشيكينج` | `deltalake.writer.writer.TYPE_CHECKING` | ثابت |
