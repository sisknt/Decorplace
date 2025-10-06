# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import date, timedelta
import logging
_logger = logging.getLogger(__name__)

class LibroReclamacion(models.Model):
    # No necesariamente crear un modelo, pero si gestionarlos desde la UI de Odoo
    # Desarrollar modelo para seleccionar el servidor de correo saliente
    # Desarrollar modelo para seleccionar a los usuarios que recibirán las notificaciones
    _name = 'libro.reclamacion'
    _description = 'Libro de Reclamaciones'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Código', copy=False, default='Nuevo', readonly=True)
    fecha = fields.Date(string='Fecha del registro', default=date.today(), required=True, readonly=True)
    nombre_cliente = fields.Char(string='Nombre del Cliente', required=True, readonly=True)
    tipo_documento = fields.Selection([
        ('dni', 'DNI'),
        ('ce', 'Carnet de Extranjería'),
        ('pasaporte', 'Pasaporte'),
    ], string='Tipo de Documento', required=True, readonly=True)
    numero_documento = fields.Char(string='Número de Documento', required=True, readonly=True)
    telefono = fields.Char(string='Teléfono', readonly=True)
    email = fields.Char(string='Correo Electrónico', readonly=True)
    departamento = fields.Char(string='Departamento', readonly=True)
    provincia = fields.Char(string='Provincia', readonly=True)
    distrito = fields.Char(string='Distrito', readonly=True)
    direccion = fields.Char(string='Dirección', readonly=True)
    referencia = fields.Char(string='Referencia', help='Referencia del cliente', readonly=True)

    fecha_compra = fields.Date(string='Fecha de Compra', readonly=True)
    numero_pedido = fields.Char(string='Número de Pedido', readonly=True)
    monto_reclamado = fields.Float(string='Monto Reclamado', readonly=True)

    tipo = fields.Selection([
        ('reclamo', 'Reclamo'),
        ('queja', 'Queja'),
    ], string='Tipo de Reclamo', required=True, readonly=True)
    descripcion = fields.Text(string='Descripción del Reclamo', required=True, readonly=True)
    pedido_consumidor = fields.Text(string='Pedido del Consumidor', required=True, readonly=True)

    estado = fields.Selection([
        ('pendiente', 'Pendiente'),
        ('en_revision', 'En Revisión'),
        ('atendido', 'Atendido'),
        ('cancelado', 'Cancelado'),
    ], string='Estado', default='pendiente', required=True)
    responsable = fields.Many2one('hr.employee', string='Responsable', ondelete='set null', readonly=True)
    tratamiento = fields.Boolean(string="Tratamiento de datos", required=True, readonly=True)
    fecha_respuesta = fields.Date(string='Fecha de Respuesta', readonly=True)

    respuesta = fields.Text(string='Respuesta del Personal', readonly=True)

    @api.model
    def create(self, vals):
        if vals.get('name', 'Nuevo') == 'Nuevo':
            vals['name'] = self.env['ir.sequence'].next_by_code('libro.reclamacion') or 'Nuevo'
        record = super(LibroReclamacion, self).create(vals)

        cliente_template = self.env.ref('libro_reclamaciones.template_cliente_reclamo')
        if record.email and cliente_template:
            cliente_template.with_context(
                object=record
            ).send_mail(record.id, force_send=True)

        config = self.env['reclamacion.config'].search([], limit=1)
        recipient_emails_personal = config.recipient_ids.mapped('email')
        
        personal_template = self.env.ref('libro_reclamaciones.template_personal_reclamo')
        if recipient_emails_personal and personal_template:
            recipient_emails_str = ','.join(recipient_emails_personal)
            personal_template.with_context(
                object=record
            ).send_mail(record.id, force_send=True, email_values={'email_to': recipient_emails_str})
        
        return record

    # Métodos para el manejo de estados y los botones de acción
    def action_en_revision(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'reclamacion.asignar.wizard',
            'view_mode': 'form',
            'target': 'new',
            'name': 'Asignar Empleados Responsables',
            'context': {
                'default_reclamacion_id': self.id,
            }
        }
        
    # def action_en_espera(self):
    #     self.ensure_one()
    #     if self.estado == 'en_revision':
    #         self.estado = 'en_espera'
        
    def action_atendido(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'reclamacion.respuesta.wizard',
            'view_mode': 'form',
            'target': 'new',
            'name': 'Registrar Respuesta',
            'context': {
                'default_reclamacion_id': self.id,
                'default_action_type': 'atendido',
            },
        }
    
    def action_cancelado(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'reclamacion.respuesta.wizard',
            'view_mode': 'form',
            'target': 'new',
            'name': 'Registrar Cancelación',
            'context': {
                'default_reclamacion_id': self.id,
                'default_action_type': 'cancelado',
            },
        }