# -*- coding: utf-8 -*-
from odoo import models, fields

class ReclamacionAsignarWizard(models.TransientModel):
    _name = 'reclamacion.asignar.wizard'
    _description = 'Wizard Asignar responsable al reclamo'

    reclamacion_id = fields.Many2one('libro.reclamacion', string='Reclamo', required=True)
    responsable_id = fields.Many2one('hr.employee', string='Empleado Responsable', required=True)

    def action_confirmar_asignacion(self):
        self.ensure_one()
        if self.reclamacion_id:
            self.reclamacion_id.write({
                'estado': 'en_revision',
                'responsable': self.responsable_id.id if self.responsable_id else False,
            })