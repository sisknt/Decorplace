# -*- coding: utf-8 -*-
{
    'name': "DCC Website Personalizaciones",

    'summary': "Personalizaciones para el sitio web de DecorPlace",

    'description': """
    Este módulo contiene personalizaciones específicas para el sitio web de DecorPlace.
    Incluye ajustes en la estructura de la página, estilos personalizados y mejoras en la experiencia del usuario.
    Las modificaciones están diseñadas para mejorar la presentación de los productos y facilitar la navegación.
    """,

    'author': "Encarnacion",
    'website': "https://www.decorplace.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'website',
    'version': '1.0',

    # any module necessary for this one to work correctly
    'depends': ['base','sale','website','l10n_latam_base'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/website_address.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'dcc_website/static/src/js/check_out.js',
            'dcc_website/static/src/scss/check_out.scss'
        ],
    },
    # only loaded in demonstration mode
    'demo': [
    ],
}

