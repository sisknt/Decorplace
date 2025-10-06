/** @odoo-module **/

import publicWidgetAddress from "@web/legacy/js/public/public_widget";

const WebAddress_min = publicWidgetAddress.Widget.extend({
    selector: 'form.checkout_autoformat',
    ubigeo: 'txt',

    start: function () {
        console.log("widget cargado");
        var zip = this.el.querySelector('input[name="zip"]');
        console.log(zip)
        this.ubigeo = '131232';
        zip.value = this.ubigeo;
        zip.textContent = this.ubigeo
    },
});

publicWidgetAddress.registry.WebAddress = WebAddress_min;

/* odoo.define('@dcc_website_min/js/address', ['@web/legacy/js/public/public_widget'], function(require) {
    'use strict';
    let __exports = {};
    const publicWidgetAddress = require("@web/legacy/js/public/public_widget")[Symbol.for("default")];
    const WebAddress_min = publicWidgetAddress.Widget.extend({
        selector: 'form.checkout_autoformat',
        ubigeo: 'txt',
        start: function() {
            console.log("widget cargado");
        },
    });
    publicWidgetAddress.registry.WebAddress = WebAddress_min;
    return __exports;
}); */