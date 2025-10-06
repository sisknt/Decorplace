/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

const WebAddress = publicWidget.Widget.extend({
    selector: 'form.checkout_autoformat',
    ubigeo: '000000',LocalDep: 'NONE',LocalPro: 'NONE',LocalDis: 'NONE',LocalUbi: 'NONE',
    events: {
        'click .a-submit': '_onSubmitForm',
    },
    start: function () {
        this.$el.on('submit', this._onSubmitForm.bind(this))
        this._super.apply(this, arguments);
        console.log("✅ ¡Formulario del checkout encontrado!");
        // Aquí puedes agregar tu lógica para manejar el formulario.
        this._setupDocReglas();
        this._initPhoneValidation();
        this._mostrarSelectState();

        this.$form = this.$el; // referencia al form
        this.sel = {
            dep: this.el.querySelector('#departamento'),
            prov: this.el.querySelector('#provincia'),
            dist: this.el.querySelector('#distrito'),
            ubigeo: this.el.querySelector('#ubigeo'),
        };
        this.tree = {}
        this._resetSelect(this.sel.dep, "Seleccione un departamento");
        this._resetSelect(this.sel.prov, "Seleccione una provincia", true);
        this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
        const url = "/ubigeos/peru/data";
        fetch(url)
            .then(r => {
                if (!r.ok) throw new Error(`HTTP ${r.status}`);
                return r.json();
            }).then(raw => {
                this.tree = this._normalizeTree(raw)
                //LLenar select departamento
                const departamentos = Object.keys(this.tree);
                //this._fillSelect(this.sel.dep, departamentos, "Seleccione un departamento");
                this._fillDepartamentosSelect(this.sel.dep, departamentos, "Seleccione un departamento");
                // Añadir los eventos de cambio
                this._addEventListener();
            }).catch(err => {
                console.error("Error al cargar los datos:", err);
            });
            return this._super.apply(this, arguments)
    },
    _onSubmitForm() {
        if (localStorage.getItem('LocalUbi')) {
            var zip = this.el.querySelector('input[name="zip"]');
            zip.value = localStorage.getItem('LocalUbi');
        }
        console.log("imprimiento valor a enviar de state_id")
        const RealState = document.querySelector('select[name="state_id"]')
        const InputVat = document.querySelector('#vat')
        localStorage.setItem('LocalVat', InputVat.value)
    },
    _mostrarInputVat() {
        const InputVat = document.querySelector('#vat')
        if (localStorage.getItem('LocalVat')) {
            InputVat.value = localStorage.getItem('LocalVat')
            InputVat.textContent = localStorage.getItem('LocalVat')
        }
    },
    _mostrarSelectState() {
        const DivState = document.querySelector('.div_state');
        if (DivState) {
            DivState.removeAttribute('style');
            console.log("Atributo style eliminado. El div debería ser visible ahora.");
        } else {
            console.warn("Elemento con clase 'div_state' no encontrado.");
        }
        const departamentos = [
            { value: "1149", text: "AMAZONAS" },
            { value: "1150", text: "ANCASH" },
            { value: "1151", text: "APURIMAC" },
            { value: "1152", text: "AREQUIPA" },
            { value: "1153", text: "AYACUCHO" },
            { value: "1154", text: "CAJAMARCA" },
            { value: "1155", text: "CALLAO" },
            { value: "1156", text: "CUSCO" },
            { value: "1157", text: "HUANCAVELICA" },
            { value: "1158", text: "HUANUCO" },
            { value: "1159", text: "ICA" },
            { value: "1160", text: "JUNIN" },
            { value: "1161", text: "LA LIBERTAD" },
            { value: "1162", text: "LAMBAYEQUE" },
            { value: "1163", text: "LIMA" },
            { value: "1164", text: "LORETO" },
            { value: "1165", text: "MADRE DE DIOS" },
            { value: "1166", text: "MOQUEGUA" },
            { value: "1167", text: "PASCO" },
            { value: "1168", text: "PIURA" },
            { value: "1169", text: "PUNO" },
            { value: "1170", text: "SAN MARTIN" },
            { value: "1171", text: "TACNA" },
            { value: "1172", text: "TUMBES" },
            { value: "1173", text: "UCAYALI" },
        ];
        const SelectState = document.querySelector('select[name="state_id"]');
        if (SelectState) {
            SelectState.innerHTML = ''
            const defaultOption = document.createElement('option')
            defaultOption.textContent = "Estado / Provincia..."
            defaultOption.value = "";
            SelectState.appendChild(defaultOption)
            departamentos.forEach(dep => {
                const option = document.createElement('option')
                option.value = dep.value
                option.textContent = dep.text
                SelectState.appendChild(option)
            });
        } else {
            console.warn("Elemento select departamentos no encontrado.")
        }
    },
    // Reglas de validación de Número de Documento según tipo.
    // 👉 función 1: aplicar reglas sin limpiar el valor
    applyDocReglas: function () {
        const typeSel = this.el.querySelector('#l10n_latam_identification_type_id');
        const vat = this.el.querySelector('#vat');
        const hint = this.el.querySelector('#vat_hint');
        const nameLabel = this.$el.find('.div_name label');
        const inputName = this.el.querySelector('#name');
        if (!typeSel || !vat) return;

        const label = (typeSel.options[typeSel.selectedIndex] || {}).text || '';

        if (/RUC/i.test(label)) {
            vat.removeAttribute('disabled');
            vat.setAttribute('maxlength', '11');
            vat.setAttribute('pattern', '\\d{11}');
            vat.placeholder = '11 dígitos';
            nameLabel.text("Razón social");
            if (hint) hint.textContent = 'RUC de 11 dígitos.';
        } else if (/DNI/i.test(label)) {
            vat.removeAttribute('disabled');
            vat.setAttribute('maxlength', '8');
            vat.setAttribute('pattern', '\\d{8}');
            vat.placeholder = '8 dígitos';
            nameLabel.text("Nombres y apellidos completos");
            if (hint) hint.textContent = 'DNI de 8 dígitos.';
        } else {
            vat.setAttribute('disabled', 'disabled');
            vat.removeAttribute('maxlength');
            vat.removeAttribute('pattern');
            vat.placeholder = '';
            if (hint) hint.textContent = 'Ingresa tu DNI o RUC.';
        }
        vat.classList.remove("doc-disabled");
        typeSel.classList.remove("doc-disabled");
        inputName.disabled = false;
        inputName.classList.remove("doc-disabled");
    },
    resetDocReglas: function () {
        const vat = this.el.querySelector('#vat');
        if (vat) vat.value = '';
        this.applyDocReglas();
    },
    _setupDocReglas: function () {
        const typeSel = this.el.querySelector('#l10n_latam_identification_type_id');
        if (!typeSel) return;

        // Listener que limpia + aplica reglas al cambiar
        if (!typeSel.dataset.listenerAttached) {
            typeSel.addEventListener('change', this.resetDocReglas.bind(this));
            typeSel.dataset.listenerAttached = "false";
        }

        // Al inicio solo aplica reglas (no limpia)
        this.applyDocReglas();
    },
    _initPhoneValidation() {
        const phone = this.el.querySelector('#phone');
        const sanitize = () => {
            phone.value = phone.value.replace(/\D/g,'')
        }
        phone.addEventListener('input', () => sanitize());
        phone.classList.remove("doc-disabled");
    },
    // FUNCIONALIDAD PARA DEPARTAMENTOS, PROVINCIAS Y DISTRITOS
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
    _fillDepartamentosSelect: function (element, data, placeholder) {
        this._resetSelect(element, placeholder)
        const count = 1149;
        data.forEach((item, index) => {
            const option = document.createElement('option');
            option.ariaLabel = count + index;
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
            option.value = item.ubigeo;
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
    _onDepartmentoChange: function(e, shouldRemove = true) {
        const SelectDepartamento = e.target
        console.log(SelectDepartamento)
        const dep = (SelectDepartamento.value || "").trim();
        if (!dep || !this.tree || !this.tree[dep]) {
            this._resetSelect(this.sel.prov, "Seleccione una provincia", true);
            this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
            if (shouldRemove) {
                localStorage.removeItem('LocalPro');
                localStorage.removeItem('LocalDis');
                localStorage.removeItem('LocalUbi');
            }
            return;
        }
        const provincias = Object.keys(this.tree[dep]);
        this._fillSelect(this.sel.prov, provincias, "Seleccione una provincia");
        this.sel.prov.disabled = false;
        this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
        localStorage.setItem('LocalDep', e.target.value);

        if (shouldRemove) {
            const SelectedOption = SelectDepartamento.options[SelectDepartamento.selectedIndex];
            const ariaLabelValue = SelectedOption ? SelectedOption.getAttribute('aria-label') : null;
            localStorage.setItem('LocalState', ariaLabelValue);
            if (localStorage.getItem('LocalPro')) {
                console.log("Removiendo LocalPro");
                localStorage.removeItem('LocalPro');
            }
            if (localStorage.getItem('LocalDis')) {
                console.log("Removiendo LocalDis");
                localStorage.removeItem('LocalDis');
            }
            if (localStorage.getItem('LocalUbi')) {
                console.log("Removiendo LocalUbi");
                localStorage.removeItem('LocalUbi');
            }
        }
        const RealState = document.querySelector('select[name="state_id"]')
        RealState.value = localStorage.getItem('LocalState');
        console.log(RealState.value)
    },
    _onProvinciaChange: function(e, shouldRemove = true) {
        const dep = (this.sel.dep.value || "").trim();
        const prov = (e.target.value || "").trim();
        const distritos = (this.tree[dep] && this.tree[dep][prov]) ? this.tree[dep][prov] : [];
        if (!dep || !prov || !distritos.length) {
            this._resetSelect(this.sel.dist, "Seleccione un distrito", true);
            if (shouldRemove) {
                localStorage.removeItem('LocalDis');
                localStorage.removeItem('LocalUbi');
            }
            return;
        }
        this._fillDistritosSelect(this.sel.dist, distritos, "Seleccione un distrito");
        this.sel.dist.disabled = false;
        localStorage.setItem('LocalPro', e.target.value);
        if (shouldRemove) {
            if (localStorage.getItem('LocalDis')) {
                localStorage.removeItem('LocalDis');
            }
            if (localStorage.getItem('LocalUbi')) {
                localStorage.removeItem('LocalUbi');
            }
        }
    },
    _onDistritoChange: function(e) {
        const select = e.target;
        const texto = select.options[select.selectedIndex].textContent;
        var zip = this.el.querySelector('input[name="zip"]');
        zip.value = e.target.value;
        zip.textContent = texto;
        //console.log(zip.value)
        //console.log(texto)
        localStorage.setItem('LocalDis', texto);
        localStorage.setItem('LocalUbi', zip.value);
    },
    _addEventListener: function () {
        this.sel.dep.addEventListener('change', this._onDepartmentoChange.bind(this));
        this.sel.prov.addEventListener('change', this._onProvinciaChange.bind(this));
        this.sel.dist.addEventListener('change', this._onDistritoChange.bind(this));
        this._storageVerificarDepartamento();
    },
    _storageVerificarDepartamento() {
        const savedDep = localStorage.getItem('LocalDep');
        if (savedDep) {
            this.sel.dep.value = localStorage.getItem('LocalDep')
            this.sel.prov.disabled = false
            this._storageVerificarProvincia();
        }
    },
    _storageVerificarProvincia() {
        const savedDep = localStorage.getItem('LocalDep');
        if (savedDep) {
            const provValue = localStorage.getItem('LocalPro');
            const event = {
                target: {
                    value: savedDep
                }
            };
            this._onDepartmentoChange.call(this, event, false);
            if (provValue) {
                this.sel.prov.value = provValue;
                this._storageVerificarDistrito();
            } else {
                this.sel.prov.selectedIndex = 0
            }
            console.log("saliendo de _storageVerificarProvincia...")
        }
    },
    _storageVerificarDistrito() {
        console.log("ingresando a DISTRITO")
        const savedProv = localStorage.getItem('LocalPro');
        if (savedProv) {
            const event = {
                target: {
                    value: savedProv
                }
            };
            this._onProvinciaChange.call(this, event, false);
            const ubiValue = localStorage.getItem('LocalUbi')
            const disValue = localStorage.getItem('LocalDis')
            if (disValue && ubiValue) {
                this.sel.dist.value = ubiValue;
            } else {
                this.sel.dist.selectedIndex = 0;
            }
        }
    },
});

publicWidget.registry.WebAddress = WebAddress;