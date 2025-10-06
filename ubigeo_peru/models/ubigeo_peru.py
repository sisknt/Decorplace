# -*- coding: utf-8 -*-
from odoo import models, fields

class UbigeoPeru(models.Model):
    _name = "ubigeo.peru"
    _description = "Ubigeo Perú (Departamentos, Provincias, Distritos y Centros Poblados)"
    _rec_name = "ubigeo"

    codigo_inei = fields.Char("Código INEI", size=10, required=True, index=True)
    ubigeo = fields.Char("Ubigeo", size=6, required=True, index=True)
    departamento = fields.Char("Departamento", required=True)
    provincia = fields.Char("Provincia", required=True)
    distrito = fields.Char("Distrito", required=True)
    centro_poblado = fields.Char("Centro Poblado", required=True)
    origen = fields.Selection([
        ('entel', 'Entel'),
        ('inei', 'INEI'),
        ('custom', 'Personalizado'),
    ], string="Origen", default='inei', required=True)
    observaciones = fields.Text("Observaciones")

    _sql_constraints = [
        ('codigo_inei_unique', 'unique(codigo_inei)', 'El Código INEI debe ser único por centro poblado.')
    ]
