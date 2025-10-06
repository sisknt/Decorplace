/** @odoo-module **/
import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.WebUbigeoSelects = publicWidget.Widget.extend({
    selector: 'form[name="libro_reclamaciones_form"]',
    events: {
        'click #tipo_reclamo': '_onClickReclamo',
        'click #tipo_queja': '_onClickQueja',
        'click #tratamiento': '_onClickTratamiento',
    },

    start: function () {
        console.log("[Ubigeo] init");

        this.$form = this.$el; // referencia al form
        this.sel = {
            dep: this.el.querySelector('#departamento'),
            prov: this.el.querySelector('#provincia'),
            dist: this.el.querySelector('#distrito'),
            distenviar: this.el.querySelector('#distrito_enviar'),
        };
        var view_reclamo = document.querySelectorAll('.view_reclamo');
        view_reclamo.forEach(div => {
            div.querySelectorAll('input').forEach(input => {
                input.disabled = true
            })
        })
        var inputPedido = document.querySelector('input[name="numero_pedido"]')
        var inputMonto = document.querySelector('input[name="monto_reclamado"]')
        inputPedido.value = '';
        inputMonto.value = '';
        
        this.tree = {}
        
        if (!this.sel.dep || !this.sel.prov || !this.sel.dist) {
            console.error("[Ubigeo] No encuentro uno de los selects #departamento/#provincia/#distrito");
            return this._super.apply(this, arguments);
        }

        // Estado inicial
        this._resetSelect(this.sel.dep, "Seleccione un departamento");
        this._resetSelect(this.sel.prov, "Seleccione una provincia", true);
        this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
        this._habilitarTratamiento();

        const url = "/ubigeos/peru/data";

        fetch(url)
            .then(r => {
                if (!r.ok) throw new Error(`HTTP ${r.status}`);
                return r.json();
            }).then(raw => {
                console.log("Objentos json recibido", raw);
                this.tree = this._normalizeTree(raw)
                console.log("Datos normalizados:", this.tree)
                //LLenar select departamento
                const departamentos = Object.keys(this.tree);
                this._fillSelect(this.sel.dep, departamentos, "Seleccione un departamento");

                // Añadir los eventos de cambio
                this._addEventListener();
            }).catch(err => {
                console.error("Error al cargar los datos:", err);
            });
            return this._super.apply(this, arguments)
    },
    _habilitarTratamiento() {
        const check = document.querySelector('#tratamiento');
        if (check) {
            check.disabled = false;  
            check.classList.remove('disabled');
        }
    },
    // Metodo para limpiar y deshabilitar un select
    _resetSelect: function (element, placeholder, disabled = false) {
        element.innerHTML = `<option value="">${placeholder}</option>`
        element.disabled = disabled;
    },
    _fillSelect: function (element, data, placeholder) {
        this._resetSelect(element, placeholder);
        data.forEach(item => {
            const option = document.createElement('option');
            option.value = item;
            option.textContent = item;
            element.appendChild(option);
        });
    },
    // Método para llenar un select de distritos con objetos (ubigeo y nombre)
    _fillDistritosSelect: function (element, data, placeholder) {
        this._resetSelect(element, placeholder);
        data.forEach(item => {
            const option = document.createElement('option');
            option.value = item.ubigeo; // El valor será el código de ubigeo
            option.textContent = item.nombre; // El texto visible será el nombre
            element.appendChild(option);
        });
        element.disabled = false;
    },
    // Normaliza y limpia los datos recibidos del servidor
    _normalizeTree: function (raw) {
        const tree = {};
        Object.entries(raw || {}).forEach(([dep, provs]) => {
            const d = (dep || "").trim();
            if (!d) return;
            tree[d] = tree[d] || {};
            Object.entries(provs || {}).forEach(([prov, dists]) => {
                const p = (prov || "").trim();
                if (!p) return;
                const uniqueDistritos = {};
                (dists || []).forEach(distritoObj => {
                    const ubigeo = (distritoObj.ubigeo || "").trim();
                    const nombre = (distritoObj.nombre || "").trim();
                    if (ubigeo && nombre) {
                        uniqueDistritos[ubigeo] = { ubigeo, nombre };
                    }
                });
                const sortedDistritos = Object.values(uniqueDistritos).sort((a, b) => a.nombre.localeCompare(b.nombre));
                tree[d][p] = sortedDistritos;
            });
        });
        const sortedTree = {};
        Object.keys(tree).sort((a,b)=>a.localeCompare(b)).forEach(d => {
            sortedTree[d] = {};
            Object.keys(tree[d]).sort((a,b)=>a.localeCompare(b)).forEach(p => {
                sortedTree[d][p] = tree[d][p];
            });
        });
        return sortedTree;
    },
    // Maneja los eventos de cambio en los selects
    _addEventListener: function () {
        this.sel.dep.addEventListener('change', (e) => {
            const dep = (e.target.value || "").trim();
            if (!dep || !this.tree[dep]) {
                this._resetSelect(this.sel.prov, "Seleccione una provincia", true);
                this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
                return;
            }
            const provincias = Object.keys(this.tree[dep]);
            this._fillSelect(this.sel.prov, provincias, "Seleccione una provincia");
            this.sel.prov.disabled = false;
            this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
        });

        this.sel.prov.addEventListener('change', (e) => {
            const dep = (this.sel.dep.value || "").trim();
            const prov = (e.target.value || "").trim();
            const distritos = (this.tree[dep] && this.tree[dep][prov]) ? this.tree[dep][prov] : [];
            if (!dep || !prov || !distritos.length) {
                this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
                return;
            }
            this._fillDistritosSelect(this.sel.dist, distritos, "Seleccione un distrito");
            this.sel.dist.disabled = false;
        });
        this.sel.dist.addEventListener('change', (e) => {
            const select = e.target;
            this.sel.distenviar.value = select.options[select.selectedIndex].text;
            console.log(this.sel.distenviar.value)
        });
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
        var view_reclamo = document.querySelectorAll('.view_reclamo');
        view_reclamo.forEach(div => {
            div.querySelectorAll('input').forEach(input => {
                input.disabled = false
            });
        })
    },
    _onClickQueja: function (ev) {
        var fechaCompraInput = this.$('#fecha_compra');
        if (fechaCompraInput.length) {
            fechaCompraInput.val('');
        }
        console.log(fechaCompraInput.val());
        var view_reclamo = document.querySelectorAll('.view_reclamo');
        view_reclamo.forEach(div => {
            div.querySelectorAll('input').forEach(input => {
                input.disabled = true
            })
        })
        var inputPedido = document.querySelector('input[name="numero_pedido"]')
        var inputMonto = document.querySelector('input[name="monto_reclamado"]')
        inputPedido.value = '';
        inputMonto.value = '';
    },
    _onClickTratamiento() {
        const check = document.querySelector('#tratamiento');
        const btn = document.querySelector('#BtnEnviarReclamo');
        if (!check || !btn) {
            console.warn("No se encontró el checkbox o el botón");
            return;
        }
        const toggleBtn = () => {
            if (check.checked) {
                btn.disabled = false;  
                btn.classList.remove('disabled');
            } else {
                btn.disabled = true;  
                btn.classList.add('disabled');
            }
        };
        // Ejecutar al cargar para inicializar estado
        toggleBtn();
        // Escuchar cambios
        check.addEventListener('change', toggleBtn);
    }


    

});

// import publicWidget from "@web/legacy/js/public/public_widget";

// publicWidget.registry.WebUbigeoSelects  = publicWidget.Widget.extend({
//     selector: 'form[name="libro_reclamaciones_form"]',

//     start: function () {
//         console.log("✅ Hola Mundo desde ubigeo_selector.js");
//     },

// });