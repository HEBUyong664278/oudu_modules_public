# -*- coding: utf-8 -*-
{
    'name': "Youdao Large Model Translation",

    'summary': """Youdao Cloud Large Model Translation, translating data content
Large scale model translation: a great assistant for translation, using this service can complete functions such as translation, polishing, and expansion. APIs can handle various complex language structures, vocabulary, and contexts, providing high-quality translation results
The translation access frequency of the Youdao Cloud model is limited, and the translation process is prone to 411 prompts, which slows down the translation speed.
    """,

    'description': """
    Youdao Large Model Translation
    
    
    """,
    'author': "永15089704278",
    'website': "https://www.oudu.net",

    'category': 'Tools',
    'version': '1.2',

    # any module necessary for this one to work correctly
    'depends': ['base'],
    'images': ['static/description/banner.png'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',

        'views/youdao_translation_api_view.xml',
        'views/youdao_language_group_view.xml',
        'views/youdao_large_model_translation_view.xml',
        'views/prompt_pop_up_view.xml',
        'views/menuitem_views.xml',
    ],
    # only loaded in demonstration mode

}
