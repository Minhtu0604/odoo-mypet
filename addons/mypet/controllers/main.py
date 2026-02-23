import json
import logging
from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class MyPetAPI(http.Controller):

    @http.route('/foo', type='http', auth='public', website=False)
    def foo_handler(self):
        return "Welcome to 'foo' API!"

    @http.route('/bar', type='http', auth='public', website=False)
    def bar_handler(self):
        data = {"content": "Welcome to 'bar' API!"}
        return request.make_response(
            json.dumps(data),
            headers=[('Content-Type', 'application/json')]
        )

    @http.route('/pet/<int:pet_id>', type='http', auth="none", cors='*', csrf=False)
    def pet_handler(self, pet_id, **kw):
        # Odoo 18 đã tự động kết nối với database hiện tại qua request.env
        # Chúng ta dùng sudo() để có quyền đọc dữ liệu mà không cần đăng nhập
        rec = request.env['my.pet'].sudo().browse(pet_id)

        if not rec.exists():
            return json.dumps({"status": "error", "content": "Pet not found"})

        response = {
            "status": "ok",
            "content": {
                "name": rec.name,
                "nickname": rec.nickname or "",
                "age": rec.age,
                "gender": rec.gender,
                "dob": rec.dob.strftime('%d/%m/%Y') if rec.dob else "",
            }
        }
        return json.dumps(response)
