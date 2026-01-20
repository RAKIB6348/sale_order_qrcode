# -*- coding: utf-8 -*-
# from odoo import http


# class SaleOrderQrcode(http.Controller):
#     @http.route('/sale_order_qrcode/sale_order_qrcode', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/sale_order_qrcode/sale_order_qrcode/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('sale_order_qrcode.listing', {
#             'root': '/sale_order_qrcode/sale_order_qrcode',
#             'objects': http.request.env['sale_order_qrcode.sale_order_qrcode'].search([]),
#         })

#     @http.route('/sale_order_qrcode/sale_order_qrcode/objects/<model("sale_order_qrcode.sale_order_qrcode"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('sale_order_qrcode.object', {
#             'object': obj
#         })

