# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError

class MyPetPlus(models.Model):
    # Chỉ dùng _inherit để Odoo biết bạn đang muốn sửa model cũ
    _inherit = "my.pet"

    # 1. Thêm trường mới (Dữ liệu sẽ được thêm vào bảng my_pet hiện tại)
    toy = fields.Char('Pet Toy', required=False)

    # 2. Ghi đè thuộc tính của trường cũ
    # Odoo sẽ tự động giữ lại kiểu dữ liệu Integer, chỉ thay đổi default
    age = fields.Integer(default=2)

    # 3. Thêm lựa chọn vào Selection
    gender = fields.Selection(selection_add=[('sterilization', 'Sterilization')],
                              ondelete={'sterilization': 'set default'})