# -*- coding: utf-8 -*-

import logging
from odoo import fields, models, api

_logger = logging.getLogger(__name__)


class YoudaoLanguageGroup(models.Model):
    _name = 'youdao.language.group'
    _description = 'Youdao Cloud Large Model Language Control Group, used for corresponding interaction of model translation API interface translation language'

    @api.model
    def _lang_get(self):
        return self.env['res.lang'].get_installed()

    name = fields.Char('name')
    code = fields.Char('Language environment code', readonly=True, store=True)
    code_api = fields.Char('API Language Environment Code', required=True)
    language = fields.Selection(selection=_lang_get, string="Select language", default=lambda self: self.env.lang)

    @api.onchange('language')
    def onchange_lang(self):
        domain = [('code', '=', self.language)]
        docs = self.env['res.lang'].search_read(domain, ['name', 'code'], limit=1)
        for doc in docs:
            self.code = doc.get('code')
            self.name = doc.get('name')
