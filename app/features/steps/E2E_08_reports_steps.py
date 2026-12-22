from behave import when, then
from features.pages.E2E_08_reports_page import ReportsPage


@when("accedo al módulo de informes")
def open_reports(context):
    context.reports_page = ReportsPage(context.driver)
    context.reports_page.open_reports()


@when("accedo al informe de personal")
def open_personal_report(context):
    context.reports_page.open_personal_report()


@then("compruebo el informe de personal")
def verify_personal_report(context):
    context.reports_page.verify_personal_report()
