# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request

class LibroReclamacionesController(http.Controller):
    @http.route('/libro_reclamaciones', type='http', auth='public', website=True, csrf=False)
    def mostrar_formulario(self, **kwargs):
        return request.render('libro_reclamaciones.template_formulario', {})

    @http.route('/libro_reclamaciones/enviar', type='http', auth='public', website=True, csrf=False)
    def enviar_formulario(self, **post):

        monto_reclamado_str = post.get('monto_reclamado')
        try:
            monto_reclamado = float(monto_reclamado_str) if monto_reclamado_str else 0.0
        except ValueError:
            monto_reclamado = 0.0

        fecha_compra = post.get('fecha_compra') or None
        tipo = post.get('tipo') 
        # Condicional de fecha_compra
        if tipo == 'queja':
            fecha_compra = None
            # return request.render('libro_reclamaciones.template_formulario', {'error_msg': error_msg, 'post': post})
        
        vals = {
            'nombre_cliente': post.get('nombre_cliente'),
            'tipo_documento': post.get('tipo_documento'),
            'numero_documento': post.get('numero_documento'),
            'telefono': post.get('telefono'),
            'email': post.get('email'),
            'direccion': post.get('direccion'),
            'referencia': post.get('referencia'),
            'departamento': post.get('departamento'),
            'provincia': post.get('provincia'),
            'distrito': post.get('distrito_enviar'),
            'fecha_compra': fecha_compra,
            'numero_pedido': post.get('numero_pedido'),
            'monto_reclamado': monto_reclamado,
            'tipo': post.get('tipo'),
            'descripcion': post.get('descripcion'),
            'pedido_consumidor': post.get('pedido_consumidor'),
            'tratamiento': post.get('tratamiento'),
        }
        if 'monto_reclamado' in post and not monto_reclamado:
            vals['monto_reclamado'] = 0.0
        if 'numero_pedido' in post and not post.get('numero_pedido'):
            pass
        print("----------------------------------------------------------------------------------")
        print(vals)
        print("----------------------------------------------------------------------------------")
        reclamacion = request.env['libro.reclamacion'].sudo().create(vals)
        template_vals = {
            'name': reclamacion.name,
            'nombre_cliente': post.get('nombre_cliente'),
            'numero_documento': post.get('numero_documento'),
            'numero_pedido': reclamacion.numero_pedido,
            'tipo': post.get('tipo', ''),
        }
        return request.render('libro_reclamaciones.template_gracias_libro_reclamaciones', template_vals)


# class LibroReclamacionesController(http.Controller):
#     @http.route('/libro_reclamaciones', type='http', auth='public', website=True, csrf=False)
#     def mostrar_formulario(self, **kwargs):
#         return request.render('libro_reclamaciones.template_formulario',{})

#     @http.route('/libro_reclamaciones/enviar', type='http', auth='public', website=True, csrf=False)
#     def enviar_formulario(self, **post):
#         request.env['libro.reclamacion'].sudo().create({
#             'nombre_cliente': post.get('nombre_cliente'),
#             'tipo_documento': post.get('tipo_documento'),
#             'numero_documento': post.get('numero_documento'),
#             'telefono': post.get('telefono'),
#             'email': post.get('email'),
#             'direccion': post.get('direccion'),
#             'referencia': post.get('referencia'),
#             'fecha_compra': post.get('fecha_compra'),
#             'numero_pedido': post.get('numero_pedido'),
#             'monto_reclamado': float(post.get('monto_reclamado', 0.0)),
#             'tipo': post.get('tipo'),
#             'descripcion': post.get('descripcion'),
#             'pedido_consumidor': post.get('pedido_consumidor')
#         })
#         return request.render('libro_reclamaciones.template_gracias', {})
