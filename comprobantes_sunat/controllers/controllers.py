# -*- coding: utf-8 -*-
# from odoo import http


# class ComprobantesSunat(http.Controller):
#     @http.route('/comprobantes_sunat/comprobantes_sunat', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/comprobantes_sunat/comprobantes_sunat/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('comprobantes_sunat.listing', {
#             'root': '/comprobantes_sunat/comprobantes_sunat',
#             'objects': http.request.env['comprobantes_sunat.comprobantes_sunat'].search([]),
#         })

#     @http.route('/comprobantes_sunat/comprobantes_sunat/objects/<model("comprobantes_sunat.comprobantes_sunat"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('comprobantes_sunat.object', {
#             'object': obj
#         })

