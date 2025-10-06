# -*- coding: utf-8 -*-

import os
import base64
from odoo import http
from odoo.http import request
import openpyxl

class ImportarImagenesController(http.Controller):

    @http.route('/importar_imagenes/importar', type='http', auth='user')
    def importar_imagenes(self):
        ruta_excel = '/Odoo17/para_subir.xlsx'
        carpeta_imagenes = '/Odoo17/carpeta_web/'

        try:
            workbook = openpyxl.load_workbook(ruta_excel)
        except Exception as e:
            return f"Error al cargar el archivo Excel: {e}"

        sheet = workbook.active

        for row in sheet.iter_rows(min_row=2, values_only=True):
            referencia_interna = row[0]
            imagen_principal = str(row[1]).strip() if row[1] else ''
            imagenes_secundarias = str(row[2]).strip() if row[2] else ''

            if not referencia_interna or not imagen_principal:
                continue

            producto = request.env['product.template'].sudo().search([('default_code', '=', referencia_interna)], limit=1)
            if not producto:
                continue

            # Imagen principal
            ruta_principal = os.path.join(carpeta_imagenes, f"{imagen_principal}.webp")
            if os.path.isfile(ruta_principal):
                with open(ruta_principal, 'rb') as f:
                    producto.image_1920 = base64.b64encode(f.read())

            # Imágenes secundarias
            if imagenes_secundarias and imagenes_secundarias != '0':
                ids_secundarios = [x.strip() for x in imagenes_secundarias.split(',')]
                for sec_id in ids_secundarios:
                    ruta_sec = os.path.join(carpeta_imagenes, f"{sec_id}.webp")
                    if os.path.isfile(ruta_sec):
                        with open(ruta_sec, 'rb') as f:
                            imagen_codificada = base64.b64encode(f.read())
                            request.env['product.image'].sudo().create({
                                'product_tmpl_id': producto.id,
                                'name': f"Imagen secundaria {sec_id}",
                                'image_1920': imagen_codificada,
                            })

        return "Importación de imágenes completada con éxito."


    @http.route('/importar_imagenes/cancelar', type='http', auth='user')
    def cancelar_subida_imagenes(self):
        ruta_excel = '/Odoo17/para_subir.xlsx'

        workbook = openpyxl.load_workbook(ruta_excel)
        sheet = workbook.active

        for row in sheet.iter_rows(min_row=2, values_only=True):
            referencia_interna = row[0]
            if not referencia_interna:
                continue

            producto = request.env['product.template'].sudo().search([('default_code', '=', referencia_interna)], limit=1)
            if not producto:
                continue

            # Limpiar imagen principal
            producto.image_1920 = False

            # Eliminar imágenes secundarias
            imagenes = request.env['product.image'].sudo().search([('product_tmpl_id', '=', producto.id)])
            imagenes.unlink()

        return "🗑️ Todas las imágenes fueron eliminadas de los productos del Excel."
    

    @http.route('/importar_imagenes/final', type='http', auth='user')
    def importar_imagenes(self):
        ruta_excel = '/Odoo17/subida_final.xlsx'
        carpeta_imagenes = '/Odoo17/imagenes_webp/'

        try:
            workbook = openpyxl.load_workbook(ruta_excel)
        except Exception as e:
            return f"Error al cargar el archivo Excel: {e}"

        sheet = workbook.active

        for row in sheet.iter_rows(min_row=2, values_only=True):
            referencia = str(row[0]).strip() if row[0] else ''
            imagen_principal = str(row[1]).strip() if row[1] else ''
            imagenes_secundarias = str(row[2]).strip() if row[2] else ''

            if not referencia or not imagen_principal:
                continue

            producto = request.env['product.template'].sudo().search([('default_code', '=', referencia)], limit=1)
            if not producto:
                continue

            # Cargar imagen principal
            ruta_principal = os.path.join(carpeta_imagenes, imagen_principal)
            if os.path.isfile(ruta_principal):
                with open(ruta_principal, 'rb') as f:
                    producto.image_1920 = base64.b64encode(f.read())

            # Cargar imágenes secundarias
            if imagenes_secundarias:
                nombres_secundarias = [img.strip() for img in imagenes_secundarias.split(',') if img.strip()]
                for nombre_img in nombres_secundarias:
                    ruta_img = os.path.join(carpeta_imagenes, nombre_img)
                    if os.path.isfile(ruta_img):
                        with open(ruta_img, 'rb') as f:
                            img_b64 = base64.b64encode(f.read())
                            request.env['product.image'].sudo().create({
                                'product_tmpl_id': producto.id,
                                'name': nombre_img,
                                'image_1920': img_b64,
                            })

        return "Importación de imágenes completada con éxito."
    
    @http.route('/limpiar/descripciones', type='http', auth='public')
    def limpiar_descripciones_http(self):
        productos = request.env['product.template'].sudo().search([])
        productos.write({
            'website_description': False,
            'ecommerce_description': False,
        })
        return "<h1>Descripciones eliminadas</h1>"

    @http.route('/importar_imagenes/permanentes', type='http', auth='public', methods=['POST'], csrf=False)
    def importar_imagenes(self):
        ruta_excel = '/Odoo17/subida_final.xlsx'
        carpeta_imagenes = '/Odoo17/imagenes_webp/'

        try:
            workbook = openpyxl.load_workbook(ruta_excel)
        except Exception as e:
            return f"Error al cargar el archivo Excel: {e}"

        sheet = workbook.active
        ProductTemplate = request.env['product.template'].sudo()
        ProductImage = request.env['product.image'].sudo()
        Attachment = request.env['ir.attachment'].sudo()

        for row in sheet.iter_rows(min_row=2, values_only=True):
            referencia = str(row[0]).strip() if row[0] else ''
            imagen_principal = str(row[1]).strip() if row[1] else ''
            imagenes_secundarias = str(row[2]).strip() if row[2] else ''

            if not referencia or not imagen_principal:
                continue

            producto = ProductTemplate.search([('default_code', '=', referencia)], limit=1)
            if not producto:
                continue

            # ✅ Imagen principal
            ruta_principal = os.path.join(carpeta_imagenes, imagen_principal)
            if os.path.isfile(ruta_principal):
                with open(ruta_principal, 'rb') as f:
                    img_b64 = base64.b64encode(f.read())
                    # Actualiza el producto
                    producto.write({'image_1920': img_b64})

                    # Crea/actualiza el attachment
                    Attachment.create({
                        'name': imagen_principal,
                        'res_model': 'product.template',
                        'res_id': producto.id,
                        'type': 'binary',
                        'datas': img_b64,
                        'mimetype': 'image/webp',  # ajusta si tus imágenes son jpg/png
                    })

            # ✅ Imágenes secundarias
            if imagenes_secundarias:
                nombres_secundarias = [img.strip() for img in imagenes_secundarias.split(',') if img.strip()]
                for nombre_img in nombres_secundarias:
                    ruta_img = os.path.join(carpeta_imagenes, nombre_img)
                    if os.path.isfile(ruta_img):
                        with open(ruta_img, 'rb') as f:
                            img_b64 = base64.b64encode(f.read())

                            existente = ProductImage.search([
                                ('product_tmpl_id', '=', producto.id),
                                ('name', '=', nombre_img)
                            ], limit=1)

                            if existente:
                                existente.write({'image_1920': img_b64})
                            # ❌ Si no existe, no lo crea (tal como pediste)

                            # Subir al ir.attachment aunque no cree ProductImage
                            Attachment.create({
                                'name': nombre_img,
                                'res_model': 'product.image',
                                'res_id': existente.id if existente else producto.id,
                                'type': 'binary',
                                'datas': img_b64,
                                'mimetype': 'image/webp',
                            })

        return "✅ Persistencia de imágenes completada con éxito y guardadas en ir.attachment."
