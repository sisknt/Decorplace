# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class dcc_website_min(models.Model):
#     _name = 'dcc_website_min.dcc_website_min'
#     _description = 'dcc_website_min.dcc_website_min'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

