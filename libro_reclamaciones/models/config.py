# -*- coding: utf-8 -*-
from odoo import models, fields

class LibroReclamacionConfig(models.Model):
    _name = 'reclamacion.config'
    _description = 'Configuración para el Módulo de Reclamos'

    name = fields.Char(string='Configuración', default='Configuración de Reclamos', required=True)
    recipient_ids = fields.Many2many(
        'res.users',
        string='Usuarios receptores',
        help='Selecciona los usuarios que recibirán notificaciones de nuevos reclamos.')

    _sql_constraints = [
        ('unique_config_name', 'UNIQUE(name)', 'Ya existe una configuración de reclamos. No se puede crear más de un registro de configuración.'),
    ]