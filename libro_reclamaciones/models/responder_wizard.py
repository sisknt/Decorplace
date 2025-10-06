# -*- coding: utf-8 -*-
from odoo import models, fields
from datetime import date

class ReclamacionRespuestaWizard(models.TransientModel):
    _name = 'reclamacion.respuesta.wizard'
    _description = 'Wizard Registrar una respuesta del reclamo'

    respuesta = fields.Text(string='Respuesta del Personal', required=True)
    reclamacion_id = fields.Many2one('libro.reclamacion', string='Reclamo')
    action_type = fields.Char(string='Tipo de acción')

    def registrar_respuesta_atendido(self):
        # Asigna la respuesta y cambia el estado del reclamo a 'atendido'
        self.ensure_one()
        if self.reclamacion_id:
            self.reclamacion_id.write({
                'respuesta': self.respuesta,
                'estado': 'atendido',
                'fecha_respuesta': date.today()
            })
            # Enviamos el correo al cliente
            template = self.env.ref('libro_reclamaciones.template_cliente_respuesta')
            template.with_context(object=self.reclamacion_id).send_mail(
                self.reclamacion_id.id,
                force_send=True
            )
            #Buscar destinatarios en la configuración
            config=self.env['reclamacion.config'].search([], limit=1)
            recipient_emails_personal = config.recipient_ids.mapped('email')
            # Enviamos el correo al personal
            if recipient_emails_personal:
                recipient_emails_str = ','.join(recipient_emails_personal)
                template_personal = self.env.ref('libro_reclamaciones.template_personal_respuesta')
                template_personal.with_context(object=self.reclamacion_id).send_mail(
                    self.reclamacion_id.id,
                    force_send=True,
                    email_values={'email_to': recipient_emails_str}
                )
    
    def registrar_respuesta_cancelado(self):
        # Asigna la respuesta y cambia el estado del reclamo a 'cancelado'
        self.ensure_one()
        if self.reclamacion_id:
            self.reclamacion_id.write({
                'respuesta': self.respuesta,
                'estado': 'cancelado',
                'fecha_respuesta': date.today()
            })
            # Enviamos el correo al cliente
            template = self.env.ref('libro_reclamaciones.template_cliente_respuesta')
            template.with_context(object=self.reclamacion_id).send_mail(
                self.reclamacion_id.id,
                force_send=True
            )
            config=self.env['reclamacion.config'].search([], limit=1)
            recipient_emails_personal = config.recipient_ids.mapped('email')
            if recipient_emails_personal:
                recipient_emails_str = ','.join(recipient_emails_personal)
                template_personal = self.env.ref('libro_reclamaciones.template_personal_respuesta')
                template_personal.with_context(object=self.reclamacion_id).send_mail(
                    self.reclamacion_id.id,
                    force_send=True,
                    email_values={'email_to': recipient_emails_str}
                )
            # Enviamos el correo al personal
            # template_personal = self.env.ref('libro_reclamaciones.template_personal_respuesta')
            # template_personal.with_context(object=self.reclamacion_id).send_mail(
                # self.reclamacion_id.id,
                # force_send=True,
                # email_values={'email_to': recipient_emails_str}
            # )