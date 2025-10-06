# -*- coding: utf-8 -*-
# from odoo import http


# class DccWebsite(http.Controller):
#     @http.route('/dcc_website/dcc_website', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/dcc_website/dcc_website/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('dcc_website.listing', {
#             'root': '/dcc_website/dcc_website',
#             'objects': http.request.env['dcc_website.dcc_website'].search([]),
#         })

#     @http.route('/dcc_website/dcc_website/objects/<model("dcc_website.dcc_website"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('dcc_website.object', {
#             'object': obj
#         })

