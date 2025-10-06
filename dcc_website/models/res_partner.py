# -*- coding: utf-8 -*-
from odoo import models, api
from odoo.exceptions import ValidationError
import re

class ResPartner(models.Model):
    _inherit = 'res.partner'

    # 1) Reemplaza la *constraint* que dispara el error de RUC.
    #    Para Perú, NO llamamos al super(); para otros países,
    #    dejamos que corra la validación nativa.
    @api.constrains('vat', 'country_id', 'l10n_latam_identification_type_id')
    def check_vat(self):
        non_pe = self.filtered(lambda p: p.country_id and p.country_id.code != 'PE')
        if non_pe:
            # Para no-PE, se mantiene el comportamiento estándar
            super(ResPartner, non_pe).check_vat()

        pe_partners = self - non_pe
        if pe_partners:
            # Para PE, aplicamos nuestra validación por tipo de documento
            pe_partners._check_vat_custom_pe()

    # 2) Nuestra validación específica para Perú (DNI 8 / RUC 11).
    def _get_doc_type_code(self, partner):
        """ Intenta resolver el tipo de doc robustamente por External ID; 
            si no existe, cae a comparar por nombre (DNI/RUC). """
        doc_type = partner.l10n_latam_identification_type_id
        if not doc_type:
            return None
        code = (doc_type.l10n_pe_vat_code or '').upper() if hasattr(doc_type, 'l10n_pe_vat_code') else ''
        if code in ('DNI', 'RUC'):
            return code
        name = (doc_type.name or '').upper()
        if name.startswith('DNI'):
            return 'DNI'
        if name.startswith('RUC'):
            return 'RUC'
        return None

    def _check_vat_custom_pe(self):
        for partner in self:
            if not partner.country_id or partner.country_id.code != 'PE':
                continue

            vat = (partner.vat or '').strip()
            doc = self._get_doc_type_code(partner)

            if doc == 'DNI':
                if not re.fullmatch(r'\d{8}', vat or ''):
                    raise ValidationError("El DNI debe tener exactamente 8 dígitos.")
            elif doc == 'RUC':
                if not re.fullmatch(r'\d{11}', vat or ''):
                    raise ValidationError("El RUC debe tener exactamente 11 dígitos.")
            else:
                # Si no reconocemos el tipo, no bloqueamos; ajusta si quieres forzar selección.
                # raise ValidationError("Debes seleccionar un tipo de documento válido.")
                pass
