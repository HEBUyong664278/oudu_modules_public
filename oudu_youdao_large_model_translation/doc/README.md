# oudu_language_content_translation

#### 介绍

{**以下是 Gitee 平台说明，您可以替换此简介**
Gitee 是 OSCHINA 推出的基于 Git 的代码托管平台（同时支持 SVN）。专为开发者提供稳定、高效、安全的云端软件开发协作平台
无论是个人、团队、或是企业，都能够用 Gitee 实现代码托管、项目管理、协作开发。企业项目请看 [https://gitee.com/enterprises](https://gitee.com/enterprises)}

#### 软件架构

软件架构说明

##### 一、此模块由三大部分组成：翻译功能，在线api接口，语言对照组

- 翻译功能：主要获取字段内容进行指定文本内容语言翻译；
- 在线api接口：接口为有道云大模型翻译的接口，用户只需在有道云平台官网开通大模型翻译，并在应用的ID、秘钥既可使用该接口功能；
- 语言对照组：由于odoo提供的语言环境代码与在线api接口的语言环境代码有所差异，故而提供odoo语言环境代码与api接口语言环境代码的对应关系，以便实现更精确的翻译；

#### 使用说明

1. 添加api接口，到有道云控制台——>自然语言翻译服务——>大模型翻译，获取应用的ID、秘钥;

2. 到语言对照组添加对应的语种代码，由于当前odoo的语种代码与api接口翻译语种代码参数可能不同，需要根据写入符合接口对应的语种代码。这样在odoo选择翻译语言时，能快速获取对应的api接口语种代码。

3. 翻译功能，创建视图添加名称，

   选择翻译字段，字段会显示可以翻译的字段，选择之后会翻译该模型字段所有内容

   选择api接口

   选择翻译语言，以当前页面字段内容进行翻译，翻译之后可能当前页面不会有变化，是因为翻译的语言会保存在对应的语言库里，需要切换到对应语言界面，比如当前是中文界面，选择翻译语言是英文，那么久需要切换到英文界面，内容才会显示英文。

   原生内容语言，选择当前字段内容所属语种，默认为空，表示自动识别内容语言；但是有些api接口可能不支持源语种的自动识别

#### 语种代码对照表地址

- 有道云：[语种支持](https://ai.youdao.com/DOCSIRMA/html/trans/api/dmxfy/index.html)

#### 语言对照组

![image-20250912040124822](../static/description/images/youdao_languae.png)

#### 在线翻译api接口

![image-20250912040124822](../static/description/images/youdao_api.png)


#### 内容翻译

![image-20250912040124822](../static/description/images/youdao_translation.png)

#### 特技

1. 使用 Readme\_XXX.md 来支持不同的语言，例如 Readme\_en.md, Readme\_zh.md
2. Gitee 官方博客 [blog.gitee.com](https://blog.gitee.com)
3. 你可以 [https://gitee.com/explore](https://gitee.com/explore) 这个地址来了解 Gitee 上的优秀开源项目
4. [GVP](https://gitee.com/gvp) 全称是 Gitee 最有价值开源项目，是综合评定出的优秀开源项目
5. Gitee 官方提供的使用手册 [https://gitee.com/help](https://gitee.com/help)
6. Gitee 封面人物是一档用来展示 Gitee 会员风采的栏目 [https://gitee.com/gitee-stars/](https://gitee.com/gitee-stars/)
