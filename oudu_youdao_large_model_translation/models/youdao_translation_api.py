# -*- coding: utf-8 -*-

import logging
from ..api_controllers.llm_translate import createRequest as get_translate_text
from odoo import fields, models, api, _

_logger = logging.getLogger(__name__)


class youdaoTranslationApi(models.Model):
    _name = 'youdao.translation.api'

    _description = 'Youdao Cloud Large Model API Translation Interface'

    name = fields.Char('name', default='youdao')
    api_key = fields.Char('API Key')
    app_secret = fields.Char('App Secret')

    def translate_youdao(self, query, from_lang, to_lang):
        target_text = get_translate_text(self.api_key, self.app_secret, query, from_lang, to_lang)
        return target_text
