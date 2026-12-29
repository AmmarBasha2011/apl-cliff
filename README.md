Last updated: 2026-12-02

# مكتبة cliff للغة APL

بناء واجهات سطر أوامر. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cliff`.

## التثبيت

```
عمار مكتبة تحميل cliff
```

أو من داخل مشروعك:

```apl
استورد cliff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cliff`، فلازم تكون متسطبة:

```
pip install cliff
```

## الكلمات اللي بتضيفها

**122 عنصراً عربياً** (الدوال: 113، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كليف_اب_اب` | `cliff.app.App` | دالة |
| `كليف_اب_اب_بريبار_إلى_شغّل_كوماند` | `cliff.app.App.prepare_to_run_command` | دالة |
| `كليف_اب_اب_برينت_هيلب_يف_ريكويستيد` | `cliff.app.App.print_help_if_requested` | دالة |
| `كليف_اب_اب_بويلد_خيار_بارسير` | `cliff.app.App.build_option_parser` | دالة |
| `كليف_اب_اب_جلب_فوزي_مطابقات` | `cliff.app.App.get_fuzzy_matches` | دالة |
| `كليف_اب_اب_شغّل` | `cliff.app.App.run` | دالة |
| `كليف_اب_اب_شغّل_سوبكوماند` | `cliff.app.App.run_subcommand` | دالة |
| `كليف_اب_اب_كلين_وب` | `cliff.app.App.clean_up` | دالة |
| `كليف_اب_اب_كونفيجور_تسجيل` | `cliff.app.App.configure_logging` | دالة |
| `كليف_اب_اب_ينتيراكت` | `cliff.app.App.interact` | دالة |
| `كليف_اب_اب_ينيتياليز_اب` | `cliff.app.App.initialize_app` | دالة |
| `كليف_ديسبلي_ديسبلي_كوماند_أساس` | `cliff.display.DisplayCommandBase` | دالة |
| `كليف_ديسبلي_ديسبلي_كوماند_أساس_برودوك_اوتبوت` | `cliff.display.DisplayCommandBase.produce_output` | دالة |
| `كليف_ديسبلي_ديسبلي_كوماند_أساس_جلب_بارسير` | `cliff.display.DisplayCommandBase.get_parser` | دالة |
| `كليف_ديسبلي_ديسبلي_كوماند_أساس_شغّل` | `cliff.display.DisplayCommandBase.run` | دالة |
| `كليف_شو_شو_واحد` | `cliff.show.ShowOne` | دالة |
| `كليف_شو_شو_واحد_برودوك_اوتبوت` | `cliff.show.ShowOne.produce_output` | دالة |
| `كليف_شو_شو_واحد_خذ_اكتيون` | `cliff.show.ShowOne.take_action` | دالة |
| `كليف_شو_شو_واحد_قاموس_2_كولومنس` | `cliff.show.ShowOne.dict2columns` | دالة |
| `كليف_شو_شو_واحد_ويث_ديتيلس` | `cliff.show.ShowOneWithDetails` | دالة |
| `كليف_شو_شو_واحد_ويث_ديتيلس_برودوك_اوتبوت` | `cliff.show.ShowOneWithDetails.produce_output` | دالة |
| `كليف_شو_شو_واحد_ويث_ديتيلس_خذ_اكتيون` | `cliff.show.ShowOneWithDetails.take_action` | دالة |
| `كليف_فورماتيرس_أساس_سينجل_فورماتير` | `cliff.formatters.base.SingleFormatter` | دالة |
| `كليف_فورماتيرس_أساس_سينجل_فورماتير_يميت_واحد` | `cliff.formatters.base.SingleFormatter.emit_one` | دالة |
| `كليف_فورماتيرس_أساس_فورماتير` | `cliff.formatters.base.Formatter` | دالة |
| `كليف_فورماتيرس_أساس_فورماتير_أضف_ارجومينت_جمّع` | `cliff.formatters.base.Formatter.add_argument_group` | دالة |
| `كليف_فورماتيرس_أساس_قائمة_فورماتير` | `cliff.formatters.base.ListFormatter` | دالة |
| `كليف_فورماتيرس_أساس_قائمة_فورماتير_يميت_قائمة` | `cliff.formatters.base.ListFormatter.emit_list` | دالة |
| `كليف_فورماتيرس_تابل_تابل_فورماتير` | `cliff.formatters.table.TableFormatter` | دالة |
| `كليف_فورماتيرس_تابل_تابل_فورماتير_أضف_ارجومينت_جمّع` | `cliff.formatters.table.TableFormatter.add_argument_group` | دالة |
| `كليف_فورماتيرس_تابل_تابل_فورماتير_أضف_روس` | `cliff.formatters.table.TableFormatter.add_rows` | دالة |
| `كليف_فورماتيرس_تابل_تابل_فورماتير_يميت_قائمة` | `cliff.formatters.table.TableFormatter.emit_list` | دالة |
| `كليف_فورماتيرس_تابل_تابل_فورماتير_يميت_واحد` | `cliff.formatters.table.TableFormatter.emit_one` | دالة |
| `كليف_فورماتيرس_جسون_فورمات_JSON_فورماتير` | `cliff.formatters.json_format.JSONFormatter` | دالة |
| `كليف_فورماتيرس_جسون_فورمات_JSON_فورماتير_أضف_ارجومينت_جمّع` | `cliff.formatters.json_format.JSONFormatter.add_argument_group` | دالة |
| `كليف_فورماتيرس_جسون_فورمات_JSON_فورماتير_يميت_قائمة` | `cliff.formatters.json_format.JSONFormatter.emit_list` | دالة |
| `كليف_فورماتيرس_جسون_فورمات_JSON_فورماتير_يميت_واحد` | `cliff.formatters.json_format.JSONFormatter.emit_one` | دالة |
| `كليف_فورماتيرس_شيل_شيل_فورماتير` | `cliff.formatters.shell.ShellFormatter` | دالة |
| `كليف_فورماتيرس_شيل_شيل_فورماتير_أضف_ارجومينت_جمّع` | `cliff.formatters.shell.ShellFormatter.add_argument_group` | دالة |
| `كليف_فورماتيرس_شيل_شيل_فورماتير_يميت_واحد` | `cliff.formatters.shell.ShellFormatter.emit_one` | دالة |
| `كليف_فورماتيرس_قيمة_قيمة_فورماتير` | `cliff.formatters.value.ValueFormatter` | دالة |
| `كليف_فورماتيرس_قيمة_قيمة_فورماتير_أضف_ارجومينت_جمّع` | `cliff.formatters.value.ValueFormatter.add_argument_group` | دالة |
| `كليف_فورماتيرس_قيمة_قيمة_فورماتير_يميت_قائمة` | `cliff.formatters.value.ValueFormatter.emit_list` | دالة |
| `كليف_فورماتيرس_قيمة_قيمة_فورماتير_يميت_واحد` | `cliff.formatters.value.ValueFormatter.emit_one` | دالة |
| `كليف_فورماتيرس_كوماسيباراتيد_CSV_ليستير` | `cliff.formatters.commaseparated.CSVLister` | دالة |
| `كليف_فورماتيرس_كوماسيباراتيد_CSV_ليستير_أضف_ارجومينت_جمّع` | `cliff.formatters.commaseparated.CSVLister.add_argument_group` | دالة |
| `كليف_فورماتيرس_كوماسيباراتيد_CSV_ليستير_يميت_قائمة` | `cliff.formatters.commaseparated.CSVLister.emit_list` | دالة |
| `كليف_فورماتيرس_يامل_فورمات_YAML_فورماتير` | `cliff.formatters.yaml_format.YAMLFormatter` | دالة |
| `كليف_فورماتيرس_يامل_فورمات_YAML_فورماتير_أضف_ارجومينت_جمّع` | `cliff.formatters.yaml_format.YAMLFormatter.add_argument_group` | دالة |
| `كليف_فورماتيرس_يامل_فورمات_YAML_فورماتير_يميت_قائمة` | `cliff.formatters.yaml_format.YAMLFormatter.emit_list` | دالة |
| `كليف_فورماتيرس_يامل_فورمات_YAML_فورماتير_يميت_واحد` | `cliff.formatters.yaml_format.YAMLFormatter.emit_one` | دالة |
| `كليف_كولومنس_فورماتابل_كولومن` | `cliff.columns.FormattableColumn` | دالة |
| `كليف_كولومنس_فورماتابل_كولومن_ماتشين_ريدابل` | `cliff.columns.FormattableColumn.machine_readable` | دالة |
| `كليف_كولومنس_فورماتابل_كولومن_هومان_ريدابل` | `cliff.columns.FormattableColumn.human_readable` | دالة |
| `كليف_كوماند_كوماند` | `cliff.command.Command` | دالة |
| `كليف_كوماند_كوماند_جلب_بارسير` | `cliff.command.Command.get_parser` | دالة |
| `كليف_كوماند_كوماند_جلب_ديسكريبتيون` | `cliff.command.Command.get_description` | دالة |
| `كليف_كوماند_كوماند_جلب_يبيلوج` | `cliff.command.Command.get_epilog` | دالة |
| `كليف_كوماند_كوماند_خذ_اكتيون` | `cliff.command.Command.take_action` | دالة |
| `كليف_كوماند_كوماند_شغّل` | `cliff.command.Command.run` | دالة |
| `كليف_كوماندماناجير_كوماند_ماناجير` | `cliff.commandmanager.CommandManager` | دالة |
| `كليف_كوماندماناجير_كوماند_ماناجير_أضف_كوماند` | `cliff.commandmanager.CommandManager.add_command` | دالة |
| `كليف_كوماندماناجير_كوماند_ماناجير_أضف_كوماند_جمّع` | `cliff.commandmanager.CommandManager.add_command_group` | دالة |
| `كليف_كوماندماناجير_كوماند_ماناجير_أضف_ليجاسي_كوماند` | `cliff.commandmanager.CommandManager.add_legacy_command` | دالة |
| `كليف_كوماندماناجير_كوماند_ماناجير_جد_كوماند` | `cliff.commandmanager.CommandManager.find_command` | دالة |
| `كليف_كوماندماناجير_كوماند_ماناجير_جلب_كوماند_جراوبس` | `cliff.commandmanager.CommandManager.get_command_groups` | دالة |
| `كليف_كوماندماناجير_كوماند_ماناجير_جلب_كوماند_ناميس` | `cliff.commandmanager.CommandManager.get_command_names` | دالة |
| `كليف_كوماندماناجير_كوماند_ماناجير_حمّل_كوماندس` | `cliff.commandmanager.CommandManager.load_commands` | دالة |
| `كليف_كوماندماناجير_ينتري_بوينت_غلاف` | `cliff.commandmanager.EntryPointWrapper` | دالة |
| `كليف_كوماندماناجير_ينتري_بوينت_غلاف_حمّل` | `cliff.commandmanager.EntryPointWrapper.load` | دالة |
| `كليف_كومبليت_كومبليت_باش` | `cliff.complete.CompleteBash` | دالة |
| `كليف_كومبليت_كومبليت_باش_جلب_تريلير` | `cliff.complete.CompleteBash.get_trailer` | دالة |
| `كليف_كومبليت_كومبليت_باش_جلب_هيدير` | `cliff.complete.CompleteBash.get_header` | دالة |
| `كليف_كومبليت_كومبليت_ديكتيوناري` | `cliff.complete.CompleteDictionary` | دالة |
| `كليف_كومبليت_كومبليت_ديكتيوناري_أضف_كوماند` | `cliff.complete.CompleteDictionary.add_command` | دالة |
| `كليف_كومبليت_كومبليت_ديكتيوناري_جلب_بيانات` | `cliff.complete.CompleteDictionary.get_data` | دالة |
| `كليف_كومبليت_كومبليت_ديكتيوناري_جلب_كوماندس` | `cliff.complete.CompleteDictionary.get_commands` | دالة |
| `كليف_كومبليت_كومبليت_شيل_أساس` | `cliff.complete.CompleteShellBase` | دالة |
| `كليف_كومبليت_كومبليت_شيل_أساس_اكتب` | `cliff.complete.CompleteShellBase.write` | دالة |
| `كليف_كومبليت_كومبليت_شيل_أساس_جلب_تريلير` | `cliff.complete.CompleteShellBase.get_trailer` | دالة |
| `كليف_كومبليت_كومبليت_شيل_أساس_جلب_هيدير` | `cliff.complete.CompleteShellBase.get_header` | دالة |
| `كليف_كومبليت_كومبليت_كوماند` | `cliff.complete.CompleteCommand` | دالة |
| `كليف_كومبليت_كومبليت_كوماند_جلب_اكتيونس` | `cliff.complete.CompleteCommand.get_actions` | دالة |
| `كليف_كومبليت_كومبليت_كوماند_جلب_بارسير` | `cliff.complete.CompleteCommand.get_parser` | دالة |
| `كليف_كومبليت_كومبليت_كوماند_خذ_اكتيون` | `cliff.complete.CompleteCommand.take_action` | دالة |
| `كليف_كومبليت_كومبليت_نو_كود` | `cliff.complete.CompleteNoCode` | دالة |
| `كليف_كومبليت_كومبليت_نو_كود_جلب_تريلير` | `cliff.complete.CompleteNoCode.get_trailer` | دالة |
| `كليف_كومبليت_كومبليت_نو_كود_جلب_هيدير` | `cliff.complete.CompleteNoCode.get_header` | دالة |
| `كليف_ليستير_ليستير` | `cliff.lister.Lister` | دالة |
| `كليف_ليستير_ليستير_برودوك_اوتبوت` | `cliff.lister.Lister.produce_output` | دالة |
| `كليف_ليستير_ليستير_جلب_بارسير` | `cliff.lister.Lister.get_parser` | دالة |
| `كليف_ليستير_ليستير_خذ_اكتيون` | `cliff.lister.Lister.take_action` | دالة |
| `كليف_هوكس_كوماند_هوك` | `cliff.hooks.CommandHook` | دالة |
| `كليف_هوكس_كوماند_هوك_بعد` | `cliff.hooks.CommandHook.after` | دالة |
| `كليف_هوكس_كوماند_هوك_جلب_بارسير` | `cliff.hooks.CommandHook.get_parser` | دالة |
| `كليف_هوكس_كوماند_هوك_جلب_يبيلوج` | `cliff.hooks.CommandHook.get_epilog` | دالة |
| `كليف_هوكس_كوماند_هوك_قبل` | `cliff.hooks.CommandHook.before` | دالة |
| `كليف_هيلب_هيلب_اكتيون` | `cliff.help.HelpAction` | دالة |
| `كليف_هيلب_هيلب_كوماند` | `cliff.help.HelpCommand` | دالة |
| `كليف_هيلب_هيلب_كوماند_جلب_بارسير` | `cliff.help.HelpCommand.get_parser` | دالة |
| `كليف_هيلب_هيلب_كوماند_خذ_اكتيون` | `cliff.help.HelpCommand.take_action` | دالة |
| `كليف_هيلب_هيلب_يكسيت` | `cliff.help.HelpExit` | دالة |
| `كليف_وتيلس_تيرمينال_ويدث` | `cliff.utils.terminal_width` | دالة |
| `كليف_وتيلس_داميراو_ليفينشتين` | `cliff.utils.damerau_levenshtein` | دالة |
| `كليف_ينتيراكتيف_ينتيراكتيف_اب` | `cliff.interactive.InteractiveApp` | دالة |
| `كليف_ينتيراكتيف_ينتيراكتيف_اب_افتراضي` | `cliff.interactive.InteractiveApp.default` | دالة |
| `كليف_ينتيراكتيف_ينتيراكتيف_اب_بريكمد` | `cliff.interactive.InteractiveApp.precmd` | دالة |
| `كليف_ينتيراكتيف_ينتيراكتيف_اب_جلب_ناميس` | `cliff.interactive.InteractiveApp.get_names` | دالة |
| `كليف_ينتيراكتيف_ينتيراكتيف_اب_دو_هيلب` | `cliff.interactive.InteractiveApp.do_help` | دالة |
| `كليف_ينتيراكتيف_ينتيراكتيف_اب_دو_يكسيت` | `cliff.interactive.InteractiveApp.do_exit` | دالة |
| `كليف_ينتيراكتيف_ينتيراكتيف_اب_كمدلوب` | `cliff.interactive.InteractiveApp.cmdloop` | دالة |
| `كليف_ينتيراكتيف_ينتيراكتيف_اب_كومبليتيديفاولت` | `cliff.interactive.InteractiveApp.completedefault` | دالة |
| `كليف_ينتيراكتيف_ينتيراكتيف_اب_هيلب_هيلب` | `cliff.interactive.InteractiveApp.help_help` | دالة |
| `كليف_اب_TYPE_تشيكينج` | `cliff.app.TYPE_CHECKING` | ثابت |
| `كليف_اب_اب_LOG_FILE_ميساج_فورمات` | `cliff.app.App.LOG_FILE_MESSAGE_FORMAT` | ثابت |
| `كليف_اب_اب_NAME` | `cliff.app.App.NAME` | ثابت |
| `كليف_اب_اب_افتراضي_اوتبوت_ينكودينج` | `cliff.app.App.DEFAULT_OUTPUT_ENCODING` | ثابت |
| `كليف_اب_اب_افتراضي_فيربوس_LEVEL` | `cliff.app.App.DEFAULT_VERBOSE_LEVEL` | ثابت |
| `كليف_اب_اب_كونسول_ميساج_فورمات` | `cliff.app.App.CONSOLE_MESSAGE_FORMAT` | ثابت |
| `كليف_كوماند_TYPE_تشيكينج` | `cliff.command.TYPE_CHECKING` | ثابت |
| `كليف_كومبليت_TYPE_تشيكينج` | `cliff.complete.TYPE_CHECKING` | ثابت |
| `كليف_ينتيراكتيف_TYPE_تشيكينج` | `cliff.interactive.TYPE_CHECKING` | ثابت |
