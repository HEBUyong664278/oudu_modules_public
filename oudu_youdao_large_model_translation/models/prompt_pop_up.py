# -*- coding: utf-8 -*-
import logging
from odoo import fields, models, api, _
_logger = logging.getLogger(__name__)


class PromptPopUp(models.TransientModel):
    _name = 'prompt.pop.up'
    _description = 'prompt pop-up'

    name = fields.Char('name', translate=True)
    time_s = fields.Integer('time')

