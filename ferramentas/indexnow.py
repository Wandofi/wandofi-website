# -*- coding: utf-8 -*-
"""Avisa o Bing (e os outros motores do IndexNow) de paginas novas ou alteradas.
Uso: python3 ferramentas/indexnow.py /ai-info/ /precos/
A chave fica na raiz do site, em 9c17a85f63db9291b38fc6031e90cb20.txt, e tem de estar publicada antes."""
import json, sys, urllib.request
CHAVE = '9c17a85f63db9291b38fc6031e90cb20'
urls = ['https://wandofi.pt' + u for u in sys.argv[1:]]
corpo = json.dumps({'host': 'wandofi.pt', 'key': CHAVE,
                    'keyLocation': 'https://wandofi.pt/%s.txt' % CHAVE,
                    'urlList': urls}).encode()
pedido = urllib.request.Request('https://api.indexnow.org/indexnow', data=corpo,
                                headers={'Content-Type': 'application/json; charset=utf-8'})
with urllib.request.urlopen(pedido, timeout=30) as r:
    print(r.status, len(urls), 'urls')
