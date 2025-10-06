# -*- coding: utf-8 -*-
# from odoo import http


# class DccWebsiteMin(http.Controller):
#     @http.route('/dcc_website_min/dcc_website_min', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/dcc_website_min/dcc_website_min/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('dcc_website_min.listing', {
#             'root': '/dcc_website_min/dcc_website_min',
#             'objects': http.request.env['dcc_website_min.dcc_website_min'].search([]),
#         })

#     @http.route('/dcc_website_min/dcc_website_min/objects/<model("dcc_website_min.dcc_website_min"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('dcc_website_min.object', {
#             'object': obj
#         })

