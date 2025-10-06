# -*- coding: utf-8 -*-
from odoo import http
from odoo.addons.website_sale.controllers.main import WebsiteSale
import logging
_logger = logging.getLogger(__name__)

class WebsiteSaleInherit(WebsiteSale):
    def _get_address_fields(self):
        fields = list(super()._get_address_fields())
        fields.append('l10n_latam_identification_type_id')
        if 'l10n_latam_identification_type_id' not in fields:
            fields.append('l10n_latam_identification_type_id')
        return fields

    def _checkout_form_save(self, mode, checkout, all_values):
        """Solo para debug: ver qué datos llegan del formulario"""
        _logger.info("🟢 checkout dict (limpio): %s", checkout)
        _logger.info("🟡 all_values dict (raw): %s", all_values)
        _logger.info("-------------------------1-------------------------")
        _logger.info("-------------------------2-------------------------")
        if all_values.get('l10n_latam_identification_type_id'):
            checkout['l10n_latam_identification_type_id'] = int(all_values['l10n_latam_identification_type_id'])
            _logger.info("✅ Forzado l10n_latam_identification_type_id en checkout: %s", checkout['l10n_latam_identification_type_id'])
        return super()._checkout_form_save(mode, checkout, all_values)