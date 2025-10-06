/** @odoo-module **/
import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.WebUbigeoSelects = publicWidget.Widget.extend({
    selector: 'form[name="libro_reclamaciones_form"]',
    events: {
        'click #tipo_reclamo': '_onClickReclamo',
        'click #tipo_queja': '_onClickQueja',
        'submit': '_onSubmitForm',
    },

    start: function () {
        console.log("[Ubigeo] init");

        this.$form = this.$el; // referencia al form
        this.sel = {
            dep: this.el.querySelector('#departamento'),
            prov: this.el.querySelector('#provincia'),
            dist: this.el.querySelector('#distrito'),
        };

        if (!this.sel.dep || !this.sel.prov || !this.sel.dist) {
            console.error("[Ubigeo] No encuentro uno de los selects #departamento/#provincia/#distrito");
            return this._super.apply(this, arguments);
        }

        // Estado inicial
        this._resetSelect(this.sel.dep, "Seleccione un departamento");
        this._resetSelect(this.sel.prov, "Seleccione una provincia", true);
        this._resetSelect(this.sel.dist, "Seleccione un distrito", true);

        const url = "/ubigeos/peru/data";

        fetch(url)
            .then(r => {
                if (!r.ok) throw new Error(`HTTP ${r.status}`);
                return r.json();
            })
            .then(raw => {
                // Normalizar árbol (trim a todo y ordenar)
                this.tree = this._normalizeTree(raw);
                console.log("[Ubigeo] Datos normalizados:", this.tree);

                // Llenar departamentos
                this._fillOptions(this.sel.dep, Object.keys(this.tree), "Seleccione un departamento");
                this.sel.prov.disabled = true;
                this.sel.dist.disabled = true;

                // Eventos (con arrow para preservar this)
                this.sel.dep.addEventListener('change', (e) => {
                    const dep = (e.target.value || "").trim();
                    console.log("[Ubigeo] Dep seleccionado:", dep, "→ Provincias:", Object.keys(this.tree[dep] || {}));
                    if (!dep || !this.tree[dep]) {
                        this._resetSelect(this.sel.prov, "Seleccione una provincia", true);
                        this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
                        return;
                    }
                    this._fillOptions(this.sel.prov, Object.keys(this.tree[dep]), "Seleccione una provincia");
                    this.sel.prov.disabled = false;
                    this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
                });

                this.sel.prov.addEventListener('change', (e) => {
                    const dep = (this.sel.dep.value || "").trim();
                    const prov = (e.target.value || "").trim();
                    const distritos = (this.tree[dep] && this.tree[dep][prov]) ? this.tree[dep][prov] : [];
                    console.log("[Ubigeo] Prov seleccionada:", prov, "→ Distritos:", distritos);
                    if (!dep || !prov || !distritos.length) {
                        this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
                        return;
                    }
                    this._fillOptions(this.sel.dist, distritos, "Seleccione un distrito");
                    this.sel.dist.disabled = false;
                });
            })
            .catch(err => {
                console.error("[Ubigeo] Error cargando datos:", err);
            });

        return this._super.apply(this, arguments);
    },
    _onSubmitForm: function (ev) {
        const tipoDoc = this.$('#tipo_documento').val();
        const numeroDoc = (this.$('#numero_documento').val() || "").trim();
        if (tipoDoc === "dni" && numeroDoc.length !== 8) {
            ev.preventDefault();
            alert("El número de documento debe tener 8 dígitos para el tipo DNI.");
            return false;
        }
        return true;
    },
    _onClickReclamo: function (ev) {
        var fechaCompraInput = this.$('#fecha_compra');
        if (fechaCompraInput.length) {
            var today = new Date();
            var dd = String(today.getDate()).padStart(2, '0');
            var mm = String(today.getMonth() + 1).padStart(2, '0');
            var yyyy = today.getFullYear();
            var todayDate = yyyy + '-' + mm + '-' + dd;
            
            fechaCompraInput.val(todayDate);
        }
        console.log(fechaCompraInput.val());
    },
    _onClickQueja: function (ev) {
        var fechaCompraInput = this.$('#fecha_compra');
        if (fechaCompraInput.length) {
            fechaCompraInput.val('');
        }
        console.log(fechaCompraInput.val());
    },
    // --- helpers ---
    _resetSelect(select, placeholder, disable = false) {
        select.innerHTML = "";
        const opt = document.createElement("option");
        opt.value = "";
        opt.textContent = placeholder;
        select.appendChild(opt);
        select.disabled = !!disable;
    },

    _fillOptions(select, values, placeholder) {
        this._resetSelect(select, placeholder, false);
        values.forEach(v => {
            const opt = document.createElement("option");
            opt.value = v;
            opt.textContent = v;
            select.appendChild(opt);
        });
    },

    _normalizeTree(raw) {
        // Devuelve {dep: {prov: [distritos...]}} con todo trim + ordenado + únicos
        const tree = {};
        Object.entries(raw || {}).forEach(([dep, provs]) => {
            const d = (dep || "").trim();
            if (!d) return;
            tree[d] = tree[d] || {};
            Object.entries(provs || {}).forEach(([prov, dists]) => {
                const p = (prov || "").trim();
                if (!p) return;
                const uniq = Array.from(new Set((dists || []).map(x => (x || "").trim()).filter(Boolean))).sort((a,b)=>a.localeCompare(b));
                tree[d][p] = uniq;
            });
        });
        // Ordenar claves de departamentos y provincias
        const sortedTree = {};
        Object.keys(tree).sort((a,b)=>a.localeCompare(b)).forEach(d => {
            sortedTree[d] = {};
            Object.keys(tree[d]).sort((a,b)=>a.localeCompare(b)).forEach(p => {
                sortedTree[d][p] = tree[d][p];
            });
        });
        return sortedTree;
    },

});

// import publicWidget from "@web/legacy/js/public/public_widget";

// publicWidget.registry.WebUbigeoSelects  = publicWidget.Widget.extend({
//     selector: 'form[name="libro_reclamaciones_form"]',

//     start: function () {
//         console.log("✅ Hola Mundo desde ubigeo_selector.js");
//     },

// });