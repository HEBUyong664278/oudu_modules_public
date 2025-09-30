import requests
import re

from .utils.AuthV3Util import addAuthParams
from odoo.exceptions import ValidationError
from odoo import _


def createRequest(APP_KEY, APP_SECRET, i, lang_from, lang_to):
    if not lang_from:
        lang_from = 'auto'
    data = {'q': i, 'from': lang_from, 'to': lang_to, 'i': i}
    addAuthParams(APP_KEY, APP_SECRET, data)
    header = {'Content-Type': 'application/x-www-form-urlencoded', 'Accept': 'text/event-stream'}
    return doCall('https://openapi.youdao.com/llm_trans', header, data, 'post')


def doCall(url, header, params, method):
    if 'get' == method:
        client = requests.get(url, params, headers=header)
    elif 'post' == method:
        client = requests.post(url, data=params, stream=True, headers=header)
    trans = re.findall(r"""data:{"transIncre":"(.*)"}""", client.text)
    code = re.findall(r"""data:{"code":"(.*?)"\$?,""", client.text)
    if trans:
        if len(trans) > 1:
            s = ''
            for e in trans:
                s += e
            return s
        else:
            return trans[0]
    elif code:
        raise ValidationError(_(f"HTTP request failed, status code： {code[0]}\n Please proceed to https://ai.youdao.com/DOCSIRMA/html/trans/api/dmxfy/index.html Solution to query the meaning of error codes"))
