# -*- coding: utf-8 -*-
{
    'name': "Libro de Reclamaciones",
    'summary': "Gestión de Libro de Reclamaciones según normativa Indecopi",

    'description': """
Permite a los clientes registrar reclamos y quejas desde la web y gestionarlos en Odoo.
    """,

    'author': "CERAMICAS KANTU SAC",
    'website': "https://ceramicaskantu.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Website',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['website'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'data/template_cliente_reclamo.xml',
        'data/template_personal_reclamo.xml',
        'views/reclamo_config_view.xml',
        'views/libro_reclamacion_menu.xml',
        'views/libro_reclamacion_views.xml',
        'views/libro_reclamacion_website.xml',
        'views/libro_reclamacion_consulta.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'libro_reclamaciones/static/src/scss/backend.scss',
        ],
        'web.assets_frontend': [
            'libro_reclamaciones/static/src/js/ubigeo_selector.js',
        ],
    },
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
}

