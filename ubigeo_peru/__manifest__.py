# -*- coding: utf-8 -*-
{
    'name': "UBIGEO PERU",

    'summary': "Gestión completa de Ubigeos del Perú",

    'description': """
Este módulo proporciona una gestión completa de los códigos UBIGEO del Perú, permitiendo la administración eficiente de departamentos, provincias y distritos.
    """,

    'author': "Encarnacion",
    'website': "https://www.ceramicaskantu.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Localization',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/ubigeo_view.xml',
        'views/ubigeo_search.xml',
        'views/menus.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

