from behave import then, when
from features.pages.E2E_16_printers_page import PrintersPage


@when("accedo a las impresoras")
def access_printers(context):
    context.printers_page = PrintersPage(context.driver)
    context.printers_page.access_printers()


@then("creo una impresora")
def create_printer(context):
    context.printers_page.create_printer()


@then("modifico una impresora")
def modify_printer(context):
    context.printers_page.modify_printer()


@then("la impresora es modificada")
def printer_modified(context):
    context.printers_page.check_printer_modified()


@then("busco la impresora")
def search_printer(context):
    context.printers_page.search_printer()


@then("voy a personalizar un ticket")
def customize_ticket(context):
    context.printers_page.customize_ticket()


@then("añado un rol")
def add_role(context):
    context.printers_page.add_role()


@then("el rol es creado")
def role_created(context):
    context.printers_page.check_role_created()


@then("modifico ese rol")
def modify_role(context):
    context.printers_page.modify_role()


@then("el rol es modificado")
def role_modified(context):
    context.printers_page.check_role_modified()


@then("borro ese rol")
def delete_role(context):
    context.printers_page.delete_role()


@then("el rol no es mostrado")
def role_not_shown(context):
    context.printers_page.check_role_deleted()