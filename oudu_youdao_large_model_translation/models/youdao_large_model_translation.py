# -*- coding: utf-8 -*-
import time
import logging
from odoo import fields, models, api, _

_logger = logging.getLogger(__name__)


class YoudaoLargeModelTranslation(models.Model):
    _name = 'youdao.large.model.translation'
    _description = 'youdao large model translation'

    name = fields.Char('name', translate=True)
    model_id = fields.Many2one('ir.model', string='Choose a translation model', ondelete="cascade")
    field_ids = fields.Many2many('ir.model.fields', string='Select fields for translation', ondelete="cascade")
    translation_id = fields.Many2one('youdao.translation.api', string='Select API interface', help='You need to select a translation interface to perform online translation')
    language_group_id = fields.Many2one('youdao.language.group', string='Select translation language',
                                        help='Language control group, designated translation content language; For more translated languages, please add them to the language comparison group')
    source_language = fields.Many2one('language.combination.group', string="Native Content Language",
                                      help="The language of the translated content is empty and defaults to automatic mode, which automatically recognizes the language of the text based on the content ")

    @api.onchange('model_id')
    def onchange_onchange(self):
        if self.field_ids:
            if self.model_id.model != self.field_ids[0].model:
                self.field_ids = False

    def youdao_translation_act(self):
        fields_list = [e.name for e in self.field_ids]
        t1 = time.time()
        for field in fields_list:
            docs = self.env[self.model_id.model].search_read([(field, '!=', False)], [field])
            lang_docs = self.env[self.model_id.model].search([(field, '!=', False)]).with_context(lang=self.language_group_id.code)
            for lang_v, vaue in zip(lang_docs, docs):
                time.sleep(0.6)  # 访问频率受限，需要放缓翻译速度
                translation = self.translation_id.translate_youdao(vaue[field], self.source_language.code_api, self.language_group_id.code_api)
                if translation:
                    lang_v.write({field: translation})
        t = time.time() - t1
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'prompt.pop.up',
            'name': _("Translation completed"),
            'view_mode': 'form',
            'context': {'default_time_s': t,
                        'create': False, 'edit': False},
            'views': [(False, 'form')],
            'target': 'new',

        }
