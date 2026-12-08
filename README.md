# مكتبة aws_cost_calculator_cli للغة APL

مكتبة cost_calculator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cost_calculator`.

## التثبيت

```
عمار مكتبة تحميل aws_cost_calculator_cli
```

أو من داخل مشروعك:

```apl
استورد cost_calculator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cost_calculator`، فلازم تكون متسطبة:

```
pip install aws-cost-calculator-cli
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 46، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوست_كالكولاتور_ابي_كلينت_استدعاء_لامبدا_ابي` | `cost_calculator.api_client.call_lambda_api` | دالة |
| `كوست_كالكولاتور_ابي_كلينت_جلب_ابي_إعداد` | `cost_calculator.api_client.get_api_config` | دالة |
| `كوست_كالكولاتور_ابي_كلينت_هل_ابي_كونفيجوريد` | `cost_calculator.api_client.is_api_configured` | دالة |
| `كوست_كالكولاتور_تريندس_اناليز_تريندس` | `cost_calculator.trends.analyze_trends` | دالة |
| `كوست_كالكولاتور_تريندس_جلب_أسبوع_كوستس` | `cost_calculator.trends.get_week_costs` | دالة |
| `كوست_كالكولاتور_تريندس_فورمات_تريندس_ماركدون` | `cost_calculator.trends.format_trends_markdown` | دالة |
| `كوست_كالكولاتور_تريندس_كومبار_ويكس` | `cost_calculator.trends.compare_weeks` | دالة |
| `كوست_كالكولاتور_دريل_اناليز_دريل_دون` | `cost_calculator.drill.analyze_drill_down` | دالة |
| `كوست_كالكولاتور_دريل_جلب_فيلتيريد_كوستس` | `cost_calculator.drill.get_filtered_costs` | دالة |
| `كوست_كالكولاتور_دريل_فورمات_دريل_دون_ماركدون` | `cost_calculator.drill.format_drill_down_markdown` | دالة |
| `كوست_كالكولاتور_دريل_كومبار_بيريودس` | `cost_calculator.drill.compare_periods` | دالة |
| `كوست_كالكولاتور_ديمينسيونس_جلب_اثينا_كولومن` | `cost_calculator.dimensions.get_athena_column` | دالة |
| `كوست_كالكولاتور_ديمينسيونس_جلب_افيلابل_ديمينسيونس` | `cost_calculator.dimensions.get_available_dimensions` | دالة |
| `كوست_كالكولاتور_ديمينسيونس_جلب_ديمينسيون_ديسكريبتيون` | `cost_calculator.dimensions.get_dimension_description` | دالة |
| `كوست_كالكولاتور_ديمينسيونس_جلب_سي_ديمينسيون` | `cost_calculator.dimensions.get_ce_dimension` | دالة |
| `كوست_كالكولاتور_ديمينسيونس_فاليدات_ديمينسيون_باكيند` | `cost_calculator.dimensions.validate_dimension_backend` | دالة |
| `كوست_كالكولاتور_ديمينسيونس_هل_اثينا_فقط` | `cost_calculator.dimensions.is_athena_only` | دالة |
| `كوست_كالكولاتور_فورينسيكس_اناليز_كلاودتريل` | `cost_calculator.forensics.analyze_cloudtrail` | دالة |
| `كوست_كالكولاتور_فورينسيكس_فورمات_ينفيستيجاتيون_ريبورت` | `cost_calculator.forensics.format_investigation_report` | دالة |
| `كوست_كالكولاتور_فورينسيكس_ينفينتوري_ريساورسيس` | `cost_calculator.forensics.inventory_resources` | دالة |
| `كوست_كالكولاتور_كلي_ابلي_اوث_خيارات` | `cost_calculator.cli.apply_auth_options` | دالة |
| `كوست_كالكولاتور_كلي_بويلد_يكسكلوسيون_صفّي` | `cost_calculator.cli.build_exclusion_filter` | دالة |
| `كوست_كالكولاتور_كلي_جد_اكاونت_بروفيل` | `cost_calculator.cli.find_account_profile` | دالة |
| `كوست_كالكولاتور_كلي_جلب_ابي_سيكريت` | `cost_calculator.cli.get_api_secret` | دالة |
| `كوست_كالكولاتور_كلي_جلب_يكسكلوسيونس` | `cost_calculator.cli.get_exclusions` | دالة |
| `كوست_كالكولاتور_كلي_حمّل_بروفيل` | `cost_calculator.cli.load_profile` | دالة |
| `كوست_كالكولاتور_كلي_كالكولات_كوستس` | `cost_calculator.cli.calculate_costs` | دالة |
| `كوست_كالكولاتور_كور_جلب_كور_إعداد` | `cost_calculator.cur.get_cur_config` | دالة |
| `كوست_كالكولاتور_كور_طبّق_سيرفيك_إلى_ضرب_كود` | `cost_calculator.cur.map_service_to_product_code` | دالة |
| `كوست_كالكولاتور_كور_فورمات_ريساورك_اوتبوت` | `cost_calculator.cur.format_resource_output` | دالة |
| `كوست_كالكولاتور_كور_كويري_كور_ريساورسيس` | `cost_calculator.cur.query_cur_resources` | دالة |
| `كوست_كالكولاتور_مونثلي_اناليز_مونثلي_تريندس` | `cost_calculator.monthly.analyze_monthly_trends` | دالة |
| `كوست_كالكولاتور_مونثلي_جلب_شهر_كوستس` | `cost_calculator.monthly.get_month_costs` | دالة |
| `كوست_كالكولاتور_مونثلي_فورمات_مونثلي_ماركدون` | `cost_calculator.monthly.format_monthly_markdown` | دالة |
| `كوست_كالكولاتور_مونثلي_كومبار_مونثس` | `cost_calculator.monthly.compare_months` | دالة |
| `كوست_كالكولاتور_هيلب_كونتينت_جلب_كل_كوماندس` | `cost_calculator.help_content.get_all_commands` | دالة |
| `كوست_كالكولاتور_هيلب_كونتينت_جلب_كل_يكسامبليس_جسون` | `cost_calculator.help_content.get_all_examples_json` | دالة |
| `كوست_كالكولاتور_هيلب_كونتينت_جلب_كوماند_هيلب` | `cost_calculator.help_content.get_command_help` | دالة |
| `كوست_كالكولاتور_هيلب_كونتينت_جلب_كوماندس_حسب_كاتيجوري` | `cost_calculator.help_content.get_commands_by_category` | دالة |
| `كوست_كالكولاتور_هيلب_كونتينت_فورمات_يكسامبليس` | `cost_calculator.help_content.format_examples` | دالة |
| `كوست_كالكولاتور_يكسيكوتور_جلب_كريدينتيالس_قاموس` | `cost_calculator.executor.get_credentials_dict` | دالة |
| `كوست_كالكولاتور_يكسيكوتور_يكسيكوت_اناليز` | `cost_calculator.executor.execute_analyze` | دالة |
| `كوست_كالكولاتور_يكسيكوتور_يكسيكوت_بروفيل_وبيراتيون` | `cost_calculator.executor.execute_profile_operation` | دالة |
| `كوست_كالكولاتور_يكسيكوتور_يكسيكوت_تريندس` | `cost_calculator.executor.execute_trends` | دالة |
| `كوست_كالكولاتور_يكسيكوتور_يكسيكوت_دريل` | `cost_calculator.executor.execute_drill` | دالة |
| `كوست_كالكولاتور_يكسيكوتور_يكسيكوت_مونثلي` | `cost_calculator.executor.execute_monthly` | دالة |
| `كوست_كالكولاتور_كلي_API_BASE_URL` | `cost_calculator.cli.API_BASE_URL` | ثابت |
| `كوست_كالكولاتور_كلي_بروفيليس_API_URL` | `cost_calculator.cli.PROFILES_API_URL` | ثابت |
