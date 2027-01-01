# -*- coding: utf-8 -*-
# myTV SUPER 直播 Py 源 · 游客版（龙直播 play/channels + 影视 class Spider 双接口）
# 只含游客可播的 3 台：TVB Plus、無綫新聞台、明珠台。
# 机制: GET user-api.mytvsuper.com/v1/channel/checkout?platform=web&country_code=HK&network_code=XX
# 出口 IP 须香港，出口变境外 checkout 回 Geo Blocked，自己套香港代理链即可。
# 流为 Widevine DASH (cenc_m mpd)，播放器须支持 DRM license（龙直播 EXO 可播）。
# 用法（龙直播带链名单行，链自己换香港代理，落地在前、前置在后）:
#   無綫新聞台,plive://落地&前置|EXO硬解?u=py://mytvsuper_游客版.py?code=C
#   TVB Plus 同理 code=B，明珠台 code=P。py 文件放手机 live/py/。
import os, sys, hashlib, time, uuid
from urllib.parse import parse_qs
import requests
sys.path.append('..')
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider:
        def __init__(self): pass

# 站点网页 JS 里写死的公开游客凭据，非个人账号
GUEST_TOKEN = "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJib3NzX2lkIjoiMDAwMDAwMDAxIiwiZGV2aWNlX3Rva2VuIjoiQ3ZmTUNzVTh4UGlpYmtDUUVrSzM5NUpnIiwiZGV2aWNlX2lkIjoiMCIsImRldmljZV90eXBlIjoid2ViIiwiZGV2aWNlX29zIjoiYnJvd3NlciIsImRybV9pZCI6bnVsbCwiZXh0cmEiOnsicHJvZmlsZV9pZCI6MX0sImlhdCI6MTY0NjI5MzQxNCwiZXhwIjoxNjQ2Mjk3MDE0fQ.t5qYMiV4RJkAZ9FfmmJtigpzNca0P5ZnI4AEXU61HWVIJd5cIUQlNufOJbN4R3MPJxs7msOVBdosIMaIhF49so_ubufqSNDDK9s3qZRpAUaHvRtiXQWCuuL3Am07IwaR6vO-yNFpNtnhTWp7V-5KkmJjmjgwtbQlwK5FU424Ef9iFu64aeounen8o5cuBuql5nRl6mFOX7QMx3Cr0XmLyJBRsuuoXlivaGzNchqT4rkmck0SUqeeBSzcpoDdFry4SXZO9I_CIK75bOX4Icw5p8ZFwAzYvE5xhTpAEdRUKMPSDMRD9Vak-WKPWhQBeV8X5LJONhaofMaq0j0HC5sM6arPQR6x2r5y5IPZwVOcUaYqJVlgXOAP72iFwCkZBm30qJV9p5eLSNWizpVUbYIEiwjcqBQ9ZZR2jqszzSEZpsTO1kwQ3jIViewwFJjffBljrp5ZsRDj-vXrdZ-tXVY4ecsgrjUXJJEEMKMCBVFLzuu5is6Hgdr8BUdm8QAPQqvvkqu7W0Gt-2YAgcU4eEG2wzx1485wxNxLgXXG10SwzH12OHxqoMl3_KP22JN9JgP6uS1Br4yLFqo-v3Z-UOAo3x_yfivgcW34uI4VHSF1JiQfJinsSWeHOGPJrDSDvrCNLZbFonX2xaWVOQ3Uf8hXum55xNufLM8Trt4Ga8CBZMY"
CHANNELS = [
        (82, 'TVB Plus', 'B', 'tvbplus'),
        (83, '無綫新聞台', 'C', 'inews'),
        (84, '明珠台', 'P', 'pearl'),
]

def _proxies():
    for k in ('https_proxy', 'HTTPS_PROXY', 'http_proxy', 'HTTP_PROXY', 'all_proxy'):
        v = os.environ.get(k)
        if v:
            return {'http': v, 'https': v}
    for p in ('files/site_proxy.txt', 'site_proxy.txt'):
        try:
            v = open(p).read().strip()
            if v:
                return {'http': v, 'https': v}
        except Exception:
            pass
    return None

def _checkout_once(code):
    headers = {'User-Agent': 'Mozilla/5.0',
               'Authorization': 'Bearer ' + GUEST_TOKEN,
               'hdid': hashlib.md5(uuid.uuid4().bytes).hexdigest(),
               'app-domain': 'com.tvb.mytvsuper.web'}
    last = None
    for _ in range(2):
        try:
            r = requests.get('https://user-api.mytvsuper.com/v1/channel/checkout',
                             params={'platform': 'web', 'country_code': 'HK',
                                     'network_code': code},
                             headers=headers, proxies=_proxies(), timeout=25)
            try:
                return r.status_code, r.json()
            except Exception:
                return r.status_code, {}
        except Exception as e:
            last = e
            time.sleep(1)
    raise last

def checkout(code):
    if code not in [c for no, name, c, path in CHANNELS]:
        raise Exception('游客版只支持 TVB Plus/無綫新聞台/明珠台')
    status, d = _checkout_once(code)
    if not d.get('profiles'):
        raise Exception(d.get('error_message') or ('checkout HTTP %s' % status))
    prof = d['profiles']
    pick = next((p for p in prof if p.get('quality') == 'auto'), prof[0])
    return pick['streaming_path'], d

def play(params):
    q = parse_qs(params or '')
    code = (q.get('code') or q.get('network_code') or [''])[0]
    if not code:
        raise Exception('params need code')
    url, d = checkout(code)
    return {'url': url, 'header': {'User-Agent': 'Mozilla/5.0'},
            'drm': {'type': 'widevine',
                    'license': 'https://wv.drm.tvb.com/wvproxy/mlicense?contentid=' + (d.get('content_id') or ''),
                    'header': {'X-Service-ID': 'super', 'X-Client-Platform': 'web',
                               'X-User-Token': GUEST_TOKEN}}}

def channels():
    return [{'name': name, 'params': 'code=' + code} for no, name, code, path in CHANNELS]

class Spider(BaseSpider):
    def getName(self): return 'myTV SUPER 游客版'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'free', 'type_name': '游客台'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': code, 'vod_name': name, 'vod_pic': '', 'vod_remarks': str(no)}
                for no, name, code, path in CHANNELS]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        code = ids[0]
        name = next((n for no, n, c, p in CHANNELS if c == code), code)
        return {'list': [{'vod_id': code, 'vod_name': name, 'vod_play_from': 'myTV SUPER',
                          'vod_play_url': name + '$' + code}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': code, 'vod_name': name}
                         for no, name, code, path in CHANNELS if key in name]}
    def playerContent(self, flag, id, vipFlags):
        r = play('code=' + id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'],
                'header': r['header'], 'drm': r['drm']}
