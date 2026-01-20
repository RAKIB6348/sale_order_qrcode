# -*- coding: utf-8 -*-
from odoo import models,fields
try:
  import qrcode
except ImportError:
  qrcode = None
try:
  import base64
except ImportError:
  base64 = None
from io import BytesIO
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    qr_code = fields.Binary("QR Code", compute='compute_qr_code')
    def compute_qr_code(self):
        for rec in self:
            if qrcode and base64:
                qr = qrcode.QRCode(
                    version=1,
                    error_correction=qrcode.constants.ERROR_CORRECT_L,
                    box_size=3,
                    border=4,
                )
                qr.add_data("Sale No : ")
                qr.add_data(rec.name)
                qr.add_data(", Customer : ")
                qr.add_data(rec.partner_id.name)
                qr.add_data(", Amount Total : ")
                qr.add_data(rec.amount_total)
                qr.make(fit=True)
                img = qr.make_image()
                temp = BytesIO()
                img.save(temp, format="PNG")
                qr_image = base64.b64encode(temp.getvalue())
                rec.update({'qr_code': qr_image})
