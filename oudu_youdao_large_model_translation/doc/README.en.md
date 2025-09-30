# oudu_language_content_translation

#### Description

{**Below is a description of the Gitee platform, you can replace this introduction**}
Gitee is a Git-based code hosting platform (also supporting SVN) launched by OSCHINA. It provides a stable, efficient, and secure cloud-based software development collaboration platform specifically
for developers
Whether it's individuals, teams, or enterprises, Gitee can be used to implement code hosting, project management, and collaborative development. For enterprise projects, please refer
to [https://gitee.com/enterprises](https://gitee.com/enterprises)}

#### Software architecture description

Software architecture description

##### 1. This module consists of three main parts: translation function, online API interface, and language control group

- Translation function: mainly obtains field content for specified text content language translation;
- AOnline API interface: The interface is for the translation of the Youdao Cloud big model. Users only need to open the big model translation on the official website of the Youdao Cloud platform and
  use the interface function in their application ID and key;
- Language control group: Due to the differences between the language environment code provided by Odoo and the language environment code of the online API interface, the corresponding relationship
  between Odoo language environment code and API interface language environment code is provided to achieve more accurate translation;

#### Instructions for Use

1. Add API interface, go to Youdao Cloud Console ->Natural Language Translation Service ->Large Model Translation, and obtain the application ID and key;

2. Add the corresponding language code to the language control group. As the current language code of Odoo may differ from the translation language code parameters of the API interface, it is
   necessary to write the language code that matches the interface. In this way, when choosing a translation language in Odoo, the corresponding API interface language code can be quickly obtained.

   The original intention of language mapping is to establish the correlation between Odoo's native language codes and API interface language codes, so that when selecting a translation language in
   Odoo, the corresponding API interface language code can be quickly obtained.

3. Translation function, create views and add names,

   Select the translation field, which will display the fields that can be translated. After selection, all the content of the model field will be translated

   Select API interface

   Select the translation language and translate based on the current page field content. After translation, the current page may not change because the translated language will be saved in the
   corresponding language library and needs to be switched to the corresponding language interface. For example, if the current interface is Chinese and the translation language is selected as
   English, it will take a long time to switch to the English interface before the content will be displayed in English.

   Native content language, select the language of the current field content, default to empty, indicating automatic recognition of content language; However, some API interfaces may not support
   automatic recognition of the source language

#### Language Code Comparison Table Address

- youdao：[language support](https://ai.youdao.com/DOCSIRMA/html/trans/api/dmxfy/index.html)

#### Language Control Group

![image-20250912040124822](../static/description/images/youdao_languae.png)

#### Online translation API interface

![image-20250912040124822](../static/description/images/youdao_api.png)

#### Content Translation

![image-20250912040124822](../static/description/images/youdao_translation.png)

#### Gitee Feature

1. You can use Readme_XXX.md to support different languages, such as Readme_en.md, Readme_zh.md
2. Gitee blog [blog.gitee.com](https://blog.gitee.com/)
3. Explore open source project https://gitee.com/explore
4. The most valuable open source project [GVP](https://gitee.com/gvp)
5. The manual of Gitee https://gitee.com/help
6. The most popular members https://gitee.com/gitee-stars/