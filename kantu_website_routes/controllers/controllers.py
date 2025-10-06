# -*- coding: utf-8 -*-
from odoo.addons.website_sale.controllers.main import WebsiteSale
from odoo import http
from odoo.http import request

class KantuWebsiteRoutes(http.Controller):

    @http.route([
        '/tienda',
        '/tienda/pagina/<int:page>',
        '/tienda/categoria/<model("product.public.category"):category>',
        '/tienda/categoria/<model("product.public.category"):category>/page/<int:page>'
    ], type='http', auth="public", website=True, sitemap=True)
    def tienda(self, page=0, category=None, search='', ppg=False, **post):
        shop_controller = WebsiteSale()
        return shop_controller.shop(page=page, category=category, search=search, ppg=ppg, **post)

    @http.route(['/tienda/carrito'], type='http', auth="public", website=True, sitemap=False)
    def carrito(self, **kw):
        shop_controller = WebsiteSale()
        return shop_controller.cart(**kw)

    @http.route(['/tienda/pago'], type='http', auth="public", website=True, sitemap=False)
    def pago(self, **kw):
        shop_controller = WebsiteSale()
        return shop_controller.checkout(**kw)

    @http.route(['/tienda/<model("product.template"):product>'], type='http', auth="public", website=True, sitemap=True)
    def producto(self, product, category='', search='', **kwargs):
        return request.render("website_sale.product", self._prepare_product_values(product, category, search, **kwargs))