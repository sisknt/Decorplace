# -*- coding: utf-8 -*-
from odoo import models, fields, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def create(self, vals):
        # enviar pedido de venta por correo electrónico
        record = super(SaleOrder, self).create(vals)
        mail_obj = self.env['mail.mail']
        mail_values = {
            'subject': 'Nuevo pedido de venta',
            'body_html': f"""
            <p>Se ha creado un nuevo pedido de venta.</p>
            <p><strong>Hora de creación:</strong> {fields.Datetime.now()}</p>
            <p><strong>Nombre del pedido:</strong> {record.name}</p>
            <p>
                <a href="/web#id={record.id}&model=sale.order&view_type=form" 
                   style="padding:10px 20px;background-color:#1976d2;color:#fff;text-decoration:none;border-radius:4px;">
                Ver Pedido
                </a>
            </p>
            """,
            'email_to': "sistemas@ceramicaskantu.com",
        }
        mail = mail_obj.create(mail_values)
        mail.send()
        return record