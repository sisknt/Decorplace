# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request, Response
import json

ALLOWED_ORIGINS = [
    "https://dev.ceramicaskantu.com", "https://www.dev.ceramicaskantu.com",
    "https://ceramicaskantu.com", "https://www.ceramicaskantu.com",
    "https://decorplace.com", "https://www.decorplace.com",
    "https://nocodb.ceramicaskantu.com",
]

class UbigeoController(http.Controller):

    @http.route('/ubigeos/peru/data', type='http', auth='public', csrf=False)
    def get_ubigeos_data(self, **kwargs):
        origin = request.httprequest.headers.get('Origin')
        if origin and origin not in ALLOWED_ORIGINS:
            return Response(
                json.dumps({"error": "Acceso no autorizado"}).encode('utf-8'),
                content_type='application/json;charset=utf-8',
                status=403
            )

        # Obtener todos los ubigeos
        Ubigeo = request.env['ubigeo.peru'].sudo()
        ubigeos = Ubigeo.search([], order="departamento, provincia, distrito")

        # Estructurar: departamento > provincia > distritos[]
        data = {}
        for u in ubigeos:
            data.setdefault(u.departamento, {}).setdefault(u.provincia, [])
            # Crea un objeto con ubigeo y nombre del distrito
            distrito_obj = {
                'ubigeo': u.ubigeo,  # Asumiendo que 'codigo_distrito' es el campo correcto en tu modelo
                'nombre': u.distrito
            }
            distritos_list = data[u.departamento][u.provincia]
            if not any(d['ubigeo'] == distrito_obj['ubigeo'] for d in distritos_list):
                distritos_list.append(distrito_obj)

        return Response(
            json.dumps(data, ensure_ascii=False).encode('utf-8'),
            headers=[
                ('Content-Type', 'application/json;charset=utf-8'),
                ('Access-Control-Allow-Origin', origin),
                ('Cache-Control', 'max-age=3600')
            ],
            status=200
        )

# -*- coding: utf-8 -*-
# from odoo import http
# from odoo.http import request, Response
# import json

# ALLOWED_ORIGINS = [
    # "https://dev.ceramicaskantu.com", "https://www.dev.ceramicaskantu.com",
    # "https://ceramicaskantu.com", "https://www.ceramicaskantu.com",
    # "https://decorplace.com", "https://www.decorplace.com",
# ]

# class UbigeoController(http.Controller):

#     @http.route('/ubigeos/peru/data', type='http', auth='public', csrf=False)
#     def get_ubigeos_data(self, **kwargs):
#         origin = request.httprequest.headers.get('Origin')
#         if origin and origin not in ALLOWED_ORIGINS:
#             return Response(
#                 json.dumps({"error": "Acceso no autorizado"}).encode('utf-8'),
#                 content_type='application/json;charset=utf-8',
#                 status=403
#             )

        # Obtener todos los ubigeos
        # Ubigeo = request.env['ubigeo.peru'].sudo()
        # ubigeos = Ubigeo.search([], order="departamento, provincia, distrito")

        # # Estructurar: departamento > provincia > distritos[]
        # data = {}
        # for u in ubigeos:
            # data.setdefault(u.departamento, {}).setdefault(u.provincia, [])
            # if u.distrito not in data[u.departamento][u.provincia]:
                # data[u.departamento][u.provincia].append(u.distrito)

        # return Response(
            # json.dumps(data, ensure_ascii=False).encode('utf-8'),
            # headers=[
                # ('Content-Type', 'application/json;charset=utf-8'),
                # ('Access-Control-Allow-Origin', origin),
                # ('Cache-Control', 'max-age=3600')
            # ],
            # status=200
        # )
