"""مولّد تلقائياً — مكتبة cliff لـ APL.

بناء واجهات سطر أوامر.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cliff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLIFF_FUNCS = {
    "كليف_اب_اب": "cliff.app.App",
    "كليف_اب_اب_بريبار_إلى_شغّل_كوماند": "cliff.app.App.prepare_to_run_command",
    "كليف_اب_اب_برينت_هيلب_يف_ريكويستيد": "cliff.app.App.print_help_if_requested",
    "كليف_اب_اب_بويلد_خيار_بارسير": "cliff.app.App.build_option_parser",
    "كليف_اب_اب_جلب_فوزي_مطابقات": "cliff.app.App.get_fuzzy_matches",
    "كليف_اب_اب_شغّل": "cliff.app.App.run",
    "كليف_اب_اب_شغّل_سوبكوماند": "cliff.app.App.run_subcommand",
    "كليف_اب_اب_كلين_وب": "cliff.app.App.clean_up",
    "كليف_اب_اب_كونفيجور_تسجيل": "cliff.app.App.configure_logging",
    "كليف_اب_اب_ينتيراكت": "cliff.app.App.interact",
    "كليف_اب_اب_ينيتياليز_اب": "cliff.app.App.initialize_app",
    "كليف_ديسبلي_ديسبلي_كوماند_أساس": "cliff.display.DisplayCommandBase",
    "كليف_ديسبلي_ديسبلي_كوماند_أساس_برودوك_اوتبوت": "cliff.display.DisplayCommandBase.produce_output",
    "كليف_ديسبلي_ديسبلي_كوماند_أساس_جلب_بارسير": "cliff.display.DisplayCommandBase.get_parser",
    "كليف_ديسبلي_ديسبلي_كوماند_أساس_شغّل": "cliff.display.DisplayCommandBase.run",
    "كليف_شو_شو_واحد": "cliff.show.ShowOne",
    "كليف_شو_شو_واحد_برودوك_اوتبوت": "cliff.show.ShowOne.produce_output",
    "كليف_شو_شو_واحد_خذ_اكتيون": "cliff.show.ShowOne.take_action",
    "كليف_شو_شو_واحد_قاموس_2_كولومنس": "cliff.show.ShowOne.dict2columns",
    "كليف_شو_شو_واحد_ويث_ديتيلس": "cliff.show.ShowOneWithDetails",
    "كليف_شو_شو_واحد_ويث_ديتيلس_برودوك_اوتبوت": "cliff.show.ShowOneWithDetails.produce_output",
    "كليف_شو_شو_واحد_ويث_ديتيلس_خذ_اكتيون": "cliff.show.ShowOneWithDetails.take_action",
    "كليف_فورماتيرس_أساس_سينجل_فورماتير": "cliff.formatters.base.SingleFormatter",
    "كليف_فورماتيرس_أساس_سينجل_فورماتير_يميت_واحد": "cliff.formatters.base.SingleFormatter.emit_one",
    "كليف_فورماتيرس_أساس_فورماتير": "cliff.formatters.base.Formatter",
    "كليف_فورماتيرس_أساس_فورماتير_أضف_ارجومينت_جمّع": "cliff.formatters.base.Formatter.add_argument_group",
    "كليف_فورماتيرس_أساس_قائمة_فورماتير": "cliff.formatters.base.ListFormatter",
    "كليف_فورماتيرس_أساس_قائمة_فورماتير_يميت_قائمة": "cliff.formatters.base.ListFormatter.emit_list",
    "كليف_فورماتيرس_تابل_تابل_فورماتير": "cliff.formatters.table.TableFormatter",
    "كليف_فورماتيرس_تابل_تابل_فورماتير_أضف_ارجومينت_جمّع": "cliff.formatters.table.TableFormatter.add_argument_group",
    "كليف_فورماتيرس_تابل_تابل_فورماتير_أضف_روس": "cliff.formatters.table.TableFormatter.add_rows",
    "كليف_فورماتيرس_تابل_تابل_فورماتير_يميت_قائمة": "cliff.formatters.table.TableFormatter.emit_list",
    "كليف_فورماتيرس_تابل_تابل_فورماتير_يميت_واحد": "cliff.formatters.table.TableFormatter.emit_one",
    "كليف_فورماتيرس_جسون_فورمات_JSON_فورماتير": "cliff.formatters.json_format.JSONFormatter",
    "كليف_فورماتيرس_جسون_فورمات_JSON_فورماتير_أضف_ارجومينت_جمّع": "cliff.formatters.json_format.JSONFormatter.add_argument_group",
    "كليف_فورماتيرس_جسون_فورمات_JSON_فورماتير_يميت_قائمة": "cliff.formatters.json_format.JSONFormatter.emit_list",
    "كليف_فورماتيرس_جسون_فورمات_JSON_فورماتير_يميت_واحد": "cliff.formatters.json_format.JSONFormatter.emit_one",
    "كليف_فورماتيرس_شيل_شيل_فورماتير": "cliff.formatters.shell.ShellFormatter",
    "كليف_فورماتيرس_شيل_شيل_فورماتير_أضف_ارجومينت_جمّع": "cliff.formatters.shell.ShellFormatter.add_argument_group",
    "كليف_فورماتيرس_شيل_شيل_فورماتير_يميت_واحد": "cliff.formatters.shell.ShellFormatter.emit_one",
    "كليف_فورماتيرس_قيمة_قيمة_فورماتير": "cliff.formatters.value.ValueFormatter",
    "كليف_فورماتيرس_قيمة_قيمة_فورماتير_أضف_ارجومينت_جمّع": "cliff.formatters.value.ValueFormatter.add_argument_group",
    "كليف_فورماتيرس_قيمة_قيمة_فورماتير_يميت_قائمة": "cliff.formatters.value.ValueFormatter.emit_list",
    "كليف_فورماتيرس_قيمة_قيمة_فورماتير_يميت_واحد": "cliff.formatters.value.ValueFormatter.emit_one",
    "كليف_فورماتيرس_كوماسيباراتيد_CSV_ليستير": "cliff.formatters.commaseparated.CSVLister",
    "كليف_فورماتيرس_كوماسيباراتيد_CSV_ليستير_أضف_ارجومينت_جمّع": "cliff.formatters.commaseparated.CSVLister.add_argument_group",
    "كليف_فورماتيرس_كوماسيباراتيد_CSV_ليستير_يميت_قائمة": "cliff.formatters.commaseparated.CSVLister.emit_list",
    "كليف_فورماتيرس_يامل_فورمات_YAML_فورماتير": "cliff.formatters.yaml_format.YAMLFormatter",
    "كليف_فورماتيرس_يامل_فورمات_YAML_فورماتير_أضف_ارجومينت_جمّع": "cliff.formatters.yaml_format.YAMLFormatter.add_argument_group",
    "كليف_فورماتيرس_يامل_فورمات_YAML_فورماتير_يميت_قائمة": "cliff.formatters.yaml_format.YAMLFormatter.emit_list",
    "كليف_فورماتيرس_يامل_فورمات_YAML_فورماتير_يميت_واحد": "cliff.formatters.yaml_format.YAMLFormatter.emit_one",
    "كليف_كولومنس_فورماتابل_كولومن": "cliff.columns.FormattableColumn",
    "كليف_كولومنس_فورماتابل_كولومن_ماتشين_ريدابل": "cliff.columns.FormattableColumn.machine_readable",
    "كليف_كولومنس_فورماتابل_كولومن_هومان_ريدابل": "cliff.columns.FormattableColumn.human_readable",
    "كليف_كوماند_كوماند": "cliff.command.Command",
    "كليف_كوماند_كوماند_جلب_بارسير": "cliff.command.Command.get_parser",
    "كليف_كوماند_كوماند_جلب_ديسكريبتيون": "cliff.command.Command.get_description",
    "كليف_كوماند_كوماند_جلب_يبيلوج": "cliff.command.Command.get_epilog",
    "كليف_كوماند_كوماند_خذ_اكتيون": "cliff.command.Command.take_action",
    "كليف_كوماند_كوماند_شغّل": "cliff.command.Command.run",
    "كليف_كوماندماناجير_كوماند_ماناجير": "cliff.commandmanager.CommandManager",
    "كليف_كوماندماناجير_كوماند_ماناجير_أضف_كوماند": "cliff.commandmanager.CommandManager.add_command",
    "كليف_كوماندماناجير_كوماند_ماناجير_أضف_كوماند_جمّع": "cliff.commandmanager.CommandManager.add_command_group",
    "كليف_كوماندماناجير_كوماند_ماناجير_أضف_ليجاسي_كوماند": "cliff.commandmanager.CommandManager.add_legacy_command",
    "كليف_كوماندماناجير_كوماند_ماناجير_جد_كوماند": "cliff.commandmanager.CommandManager.find_command",
    "كليف_كوماندماناجير_كوماند_ماناجير_جلب_كوماند_جراوبس": "cliff.commandmanager.CommandManager.get_command_groups",
    "كليف_كوماندماناجير_كوماند_ماناجير_جلب_كوماند_ناميس": "cliff.commandmanager.CommandManager.get_command_names",
    "كليف_كوماندماناجير_كوماند_ماناجير_حمّل_كوماندس": "cliff.commandmanager.CommandManager.load_commands",
    "كليف_كوماندماناجير_ينتري_بوينت_غلاف": "cliff.commandmanager.EntryPointWrapper",
    "كليف_كوماندماناجير_ينتري_بوينت_غلاف_حمّل": "cliff.commandmanager.EntryPointWrapper.load",
    "كليف_كومبليت_كومبليت_باش": "cliff.complete.CompleteBash",
    "كليف_كومبليت_كومبليت_باش_جلب_تريلير": "cliff.complete.CompleteBash.get_trailer",
    "كليف_كومبليت_كومبليت_باش_جلب_هيدير": "cliff.complete.CompleteBash.get_header",
    "كليف_كومبليت_كومبليت_ديكتيوناري": "cliff.complete.CompleteDictionary",
    "كليف_كومبليت_كومبليت_ديكتيوناري_أضف_كوماند": "cliff.complete.CompleteDictionary.add_command",
    "كليف_كومبليت_كومبليت_ديكتيوناري_جلب_بيانات": "cliff.complete.CompleteDictionary.get_data",
    "كليف_كومبليت_كومبليت_ديكتيوناري_جلب_كوماندس": "cliff.complete.CompleteDictionary.get_commands",
    "كليف_كومبليت_كومبليت_شيل_أساس": "cliff.complete.CompleteShellBase",
    "كليف_كومبليت_كومبليت_شيل_أساس_اكتب": "cliff.complete.CompleteShellBase.write",
    "كليف_كومبليت_كومبليت_شيل_أساس_جلب_تريلير": "cliff.complete.CompleteShellBase.get_trailer",
    "كليف_كومبليت_كومبليت_شيل_أساس_جلب_هيدير": "cliff.complete.CompleteShellBase.get_header",
    "كليف_كومبليت_كومبليت_كوماند": "cliff.complete.CompleteCommand",
    "كليف_كومبليت_كومبليت_كوماند_جلب_اكتيونس": "cliff.complete.CompleteCommand.get_actions",
    "كليف_كومبليت_كومبليت_كوماند_جلب_بارسير": "cliff.complete.CompleteCommand.get_parser",
    "كليف_كومبليت_كومبليت_كوماند_خذ_اكتيون": "cliff.complete.CompleteCommand.take_action",
    "كليف_كومبليت_كومبليت_نو_كود": "cliff.complete.CompleteNoCode",
    "كليف_كومبليت_كومبليت_نو_كود_جلب_تريلير": "cliff.complete.CompleteNoCode.get_trailer",
    "كليف_كومبليت_كومبليت_نو_كود_جلب_هيدير": "cliff.complete.CompleteNoCode.get_header",
    "كليف_ليستير_ليستير": "cliff.lister.Lister",
    "كليف_ليستير_ليستير_برودوك_اوتبوت": "cliff.lister.Lister.produce_output",
    "كليف_ليستير_ليستير_جلب_بارسير": "cliff.lister.Lister.get_parser",
    "كليف_ليستير_ليستير_خذ_اكتيون": "cliff.lister.Lister.take_action",
    "كليف_هوكس_كوماند_هوك": "cliff.hooks.CommandHook",
    "كليف_هوكس_كوماند_هوك_بعد": "cliff.hooks.CommandHook.after",
    "كليف_هوكس_كوماند_هوك_جلب_بارسير": "cliff.hooks.CommandHook.get_parser",
    "كليف_هوكس_كوماند_هوك_جلب_يبيلوج": "cliff.hooks.CommandHook.get_epilog",
    "كليف_هوكس_كوماند_هوك_قبل": "cliff.hooks.CommandHook.before",
    "كليف_هيلب_هيلب_اكتيون": "cliff.help.HelpAction",
    "كليف_هيلب_هيلب_كوماند": "cliff.help.HelpCommand",
    "كليف_هيلب_هيلب_كوماند_جلب_بارسير": "cliff.help.HelpCommand.get_parser",
    "كليف_هيلب_هيلب_كوماند_خذ_اكتيون": "cliff.help.HelpCommand.take_action",
    "كليف_هيلب_هيلب_يكسيت": "cliff.help.HelpExit",
    "كليف_وتيلس_تيرمينال_ويدث": "cliff.utils.terminal_width",
    "كليف_وتيلس_داميراو_ليفينشتين": "cliff.utils.damerau_levenshtein",
    "كليف_ينتيراكتيف_ينتيراكتيف_اب": "cliff.interactive.InteractiveApp",
    "كليف_ينتيراكتيف_ينتيراكتيف_اب_افتراضي": "cliff.interactive.InteractiveApp.default",
    "كليف_ينتيراكتيف_ينتيراكتيف_اب_بريكمد": "cliff.interactive.InteractiveApp.precmd",
    "كليف_ينتيراكتيف_ينتيراكتيف_اب_جلب_ناميس": "cliff.interactive.InteractiveApp.get_names",
    "كليف_ينتيراكتيف_ينتيراكتيف_اب_دو_هيلب": "cliff.interactive.InteractiveApp.do_help",
    "كليف_ينتيراكتيف_ينتيراكتيف_اب_دو_يكسيت": "cliff.interactive.InteractiveApp.do_exit",
    "كليف_ينتيراكتيف_ينتيراكتيف_اب_كمدلوب": "cliff.interactive.InteractiveApp.cmdloop",
    "كليف_ينتيراكتيف_ينتيراكتيف_اب_كومبليتيديفاولت": "cliff.interactive.InteractiveApp.completedefault",
    "كليف_ينتيراكتيف_ينتيراكتيف_اب_هيلب_هيلب": "cliff.interactive.InteractiveApp.help_help",
}

CLIFF_CONSTS = {
    "كليف_اب_TYPE_تشيكينج": "cliff.app.TYPE_CHECKING",
    "كليف_اب_اب_LOG_FILE_ميساج_فورمات": "cliff.app.App.LOG_FILE_MESSAGE_FORMAT",
    "كليف_اب_اب_NAME": "cliff.app.App.NAME",
    "كليف_اب_اب_افتراضي_اوتبوت_ينكودينج": "cliff.app.App.DEFAULT_OUTPUT_ENCODING",
    "كليف_اب_اب_افتراضي_فيربوس_LEVEL": "cliff.app.App.DEFAULT_VERBOSE_LEVEL",
    "كليف_اب_اب_كونسول_ميساج_فورمات": "cliff.app.App.CONSOLE_MESSAGE_FORMAT",
    "كليف_كوماند_TYPE_تشيكينج": "cliff.command.TYPE_CHECKING",
    "كليف_كومبليت_TYPE_تشيكينج": "cliff.complete.TYPE_CHECKING",
    "كليف_ينتيراكتيف_TYPE_تشيكينج": "cliff.interactive.TYPE_CHECKING",
}

IMPORT_MODULES = ['cliff', 'cliff.app', 'cliff.columns', 'cliff.command', 'cliff.commandmanager', 'cliff.complete', 'cliff.display', 'cliff.formatters.base', 'cliff.formatters.commaseparated', 'cliff.formatters.json_format', 'cliff.formatters.shell', 'cliff.formatters.table', 'cliff.formatters.value', 'cliff.formatters.yaml_format', 'cliff.help', 'cliff.hooks', 'cliff.interactive', 'cliff.lister', 'cliff.show', 'cliff.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cliff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLIFF_HELP = [
    "# cliff - بناء واجهات سطر أوامر",
]

_CLIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cliff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLIFF_CONSTS:
        return CLIFF_CONSTS[word]
    if word in CLIFF_FUNCS:
        return CLIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLIFF_TOKEN.sub(_cliff_replace, text)
