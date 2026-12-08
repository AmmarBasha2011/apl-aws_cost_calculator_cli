"""مولّد تلقائياً — مكتبة aws_cost_calculator_cli لـ APL.

مكتبة cost_calculator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cost_calculator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWS_COST_CALCULATOR_CLI_FUNCS = {
    "كوست_كالكولاتور_ابي_كلينت_استدعاء_لامبدا_ابي": "cost_calculator.api_client.call_lambda_api",
    "كوست_كالكولاتور_ابي_كلينت_جلب_ابي_إعداد": "cost_calculator.api_client.get_api_config",
    "كوست_كالكولاتور_ابي_كلينت_هل_ابي_كونفيجوريد": "cost_calculator.api_client.is_api_configured",
    "كوست_كالكولاتور_تريندس_اناليز_تريندس": "cost_calculator.trends.analyze_trends",
    "كوست_كالكولاتور_تريندس_جلب_أسبوع_كوستس": "cost_calculator.trends.get_week_costs",
    "كوست_كالكولاتور_تريندس_فورمات_تريندس_ماركدون": "cost_calculator.trends.format_trends_markdown",
    "كوست_كالكولاتور_تريندس_كومبار_ويكس": "cost_calculator.trends.compare_weeks",
    "كوست_كالكولاتور_دريل_اناليز_دريل_دون": "cost_calculator.drill.analyze_drill_down",
    "كوست_كالكولاتور_دريل_جلب_فيلتيريد_كوستس": "cost_calculator.drill.get_filtered_costs",
    "كوست_كالكولاتور_دريل_فورمات_دريل_دون_ماركدون": "cost_calculator.drill.format_drill_down_markdown",
    "كوست_كالكولاتور_دريل_كومبار_بيريودس": "cost_calculator.drill.compare_periods",
    "كوست_كالكولاتور_ديمينسيونس_جلب_اثينا_كولومن": "cost_calculator.dimensions.get_athena_column",
    "كوست_كالكولاتور_ديمينسيونس_جلب_افيلابل_ديمينسيونس": "cost_calculator.dimensions.get_available_dimensions",
    "كوست_كالكولاتور_ديمينسيونس_جلب_ديمينسيون_ديسكريبتيون": "cost_calculator.dimensions.get_dimension_description",
    "كوست_كالكولاتور_ديمينسيونس_جلب_سي_ديمينسيون": "cost_calculator.dimensions.get_ce_dimension",
    "كوست_كالكولاتور_ديمينسيونس_فاليدات_ديمينسيون_باكيند": "cost_calculator.dimensions.validate_dimension_backend",
    "كوست_كالكولاتور_ديمينسيونس_هل_اثينا_فقط": "cost_calculator.dimensions.is_athena_only",
    "كوست_كالكولاتور_فورينسيكس_اناليز_كلاودتريل": "cost_calculator.forensics.analyze_cloudtrail",
    "كوست_كالكولاتور_فورينسيكس_فورمات_ينفيستيجاتيون_ريبورت": "cost_calculator.forensics.format_investigation_report",
    "كوست_كالكولاتور_فورينسيكس_ينفينتوري_ريساورسيس": "cost_calculator.forensics.inventory_resources",
    "كوست_كالكولاتور_كلي_ابلي_اوث_خيارات": "cost_calculator.cli.apply_auth_options",
    "كوست_كالكولاتور_كلي_بويلد_يكسكلوسيون_صفّي": "cost_calculator.cli.build_exclusion_filter",
    "كوست_كالكولاتور_كلي_جد_اكاونت_بروفيل": "cost_calculator.cli.find_account_profile",
    "كوست_كالكولاتور_كلي_جلب_ابي_سيكريت": "cost_calculator.cli.get_api_secret",
    "كوست_كالكولاتور_كلي_جلب_يكسكلوسيونس": "cost_calculator.cli.get_exclusions",
    "كوست_كالكولاتور_كلي_حمّل_بروفيل": "cost_calculator.cli.load_profile",
    "كوست_كالكولاتور_كلي_كالكولات_كوستس": "cost_calculator.cli.calculate_costs",
    "كوست_كالكولاتور_كور_جلب_كور_إعداد": "cost_calculator.cur.get_cur_config",
    "كوست_كالكولاتور_كور_طبّق_سيرفيك_إلى_ضرب_كود": "cost_calculator.cur.map_service_to_product_code",
    "كوست_كالكولاتور_كور_فورمات_ريساورك_اوتبوت": "cost_calculator.cur.format_resource_output",
    "كوست_كالكولاتور_كور_كويري_كور_ريساورسيس": "cost_calculator.cur.query_cur_resources",
    "كوست_كالكولاتور_مونثلي_اناليز_مونثلي_تريندس": "cost_calculator.monthly.analyze_monthly_trends",
    "كوست_كالكولاتور_مونثلي_جلب_شهر_كوستس": "cost_calculator.monthly.get_month_costs",
    "كوست_كالكولاتور_مونثلي_فورمات_مونثلي_ماركدون": "cost_calculator.monthly.format_monthly_markdown",
    "كوست_كالكولاتور_مونثلي_كومبار_مونثس": "cost_calculator.monthly.compare_months",
    "كوست_كالكولاتور_هيلب_كونتينت_جلب_كل_كوماندس": "cost_calculator.help_content.get_all_commands",
    "كوست_كالكولاتور_هيلب_كونتينت_جلب_كل_يكسامبليس_جسون": "cost_calculator.help_content.get_all_examples_json",
    "كوست_كالكولاتور_هيلب_كونتينت_جلب_كوماند_هيلب": "cost_calculator.help_content.get_command_help",
    "كوست_كالكولاتور_هيلب_كونتينت_جلب_كوماندس_حسب_كاتيجوري": "cost_calculator.help_content.get_commands_by_category",
    "كوست_كالكولاتور_هيلب_كونتينت_فورمات_يكسامبليس": "cost_calculator.help_content.format_examples",
    "كوست_كالكولاتور_يكسيكوتور_جلب_كريدينتيالس_قاموس": "cost_calculator.executor.get_credentials_dict",
    "كوست_كالكولاتور_يكسيكوتور_يكسيكوت_اناليز": "cost_calculator.executor.execute_analyze",
    "كوست_كالكولاتور_يكسيكوتور_يكسيكوت_بروفيل_وبيراتيون": "cost_calculator.executor.execute_profile_operation",
    "كوست_كالكولاتور_يكسيكوتور_يكسيكوت_تريندس": "cost_calculator.executor.execute_trends",
    "كوست_كالكولاتور_يكسيكوتور_يكسيكوت_دريل": "cost_calculator.executor.execute_drill",
    "كوست_كالكولاتور_يكسيكوتور_يكسيكوت_مونثلي": "cost_calculator.executor.execute_monthly",
}

AWS_COST_CALCULATOR_CLI_CONSTS = {
    "كوست_كالكولاتور_كلي_API_BASE_URL": "cost_calculator.cli.API_BASE_URL",
    "كوست_كالكولاتور_كلي_بروفيليس_API_URL": "cost_calculator.cli.PROFILES_API_URL",
}

IMPORT_MODULES = ['cost_calculator', 'cost_calculator.api_client', 'cost_calculator.cli', 'cost_calculator.cur', 'cost_calculator.dimensions', 'cost_calculator.drill', 'cost_calculator.executor', 'cost_calculator.forensics', 'cost_calculator.help_content', 'cost_calculator.monthly', 'cost_calculator.trends']
IMPORT_CHECK = r"(?<![\w.])(?:cost_calculator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWS_COST_CALCULATOR_CLI_HELP = [
    "# aws_cost_calculator_cli - مكتبة cost_calculator للغة APL",
]

_AWS_COST_CALCULATOR_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aws_cost_calculator_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWS_COST_CALCULATOR_CLI_CONSTS:
        return AWS_COST_CALCULATOR_CLI_CONSTS[word]
    if word in AWS_COST_CALCULATOR_CLI_FUNCS:
        return AWS_COST_CALCULATOR_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWS_COST_CALCULATOR_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWS_COST_CALCULATOR_CLI_TOKEN.sub(_aws_cost_calculator_cli_replace, text)
