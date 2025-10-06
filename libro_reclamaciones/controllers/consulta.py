# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request, Response

class ConsultaReclamo(http.Controller):

    @http.route('/libro_reclamaciones/consulta', type='http', auth='public', website=True)
    def index(self, **kw):
        return request.render('libro_reclamaciones.template_reclamo_consulta')

    @http.route('/libro_reclamaciones/consulta/reclamo', type='http', auth='public', methods=['POST'], website=True, csrf=False)
    def buscar_reclamo(self, **kw):
        codigo = kw.get('codigo')
        documento = kw.get('documento')
        values = {}
        
        reclamo = request.env['libro.reclamacion'].sudo().search([
            ('name', '=', codigo),
            ('numero_documento', '=', documento)
        ], limit=1)

        if reclamo:
            values['reclamo'] = reclamo
            state_classes = {
                'pendiente': 'text-bg-secondary',
                'en_revision': 'text-bg-warning',
                'atendido': 'text-bg-success',
                'cancelado': 'text-bg-danger',
            }
            values['state_class'] = f"badge fs-6 {state_classes.get(reclamo.estado, 'badge-secondary')}"
        else:
            values['error'] = 'Reclamo no encontrado. Por favor, verifica el código y el número de documento.'

        return request.render('libro_reclamaciones.template_reclamo_consulta', values)