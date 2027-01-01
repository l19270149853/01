# -*- coding: utf-8 -*-
# 深圳广播电影电视集团 sztv Py 源（龙直播 play/channels + 影视 class Spider 双接口）
# 机制（2026-12-31 实测）:
#   官网 www.sztv.com.cn/dianshi.shtml?id=7867，播放器 iframe /pindao/index.html?liveId=<liveId>
#   频道表 https://sztv-live.sztv.com.cn/info.json（带 sign，见下），电视 8 台 + 广播 5 台（广播不进名单）
#   取钥: GET https://hls-api.sztv.com.cn/getCutvHlsLiveKey?t=<秒>&id=<liveId>
#         &token=md5(t+liveId+"cutvLiveStream|Dream2017")&at=1
#         回混淆串，Z 解码（对半轮换+逆序+base64）得 aa
#   流: https://sztv-live.sztv.com.cn/<liveId>/500/<aa>.m3u8?sign=md5(K+path+tHex)&t=<tHex>
#       tHex = hex((now_ms+7200000)//1000)，签名 2 小时有效；分片相对路径不用签名
#   清晰度: 只有 500 一档，实测 H.264 1920x1080；深圳卫视4K 为 3840x2160
#   源站按出口 IP 拦（沙箱海外出口 403，广东电信出口通），大陆直连不用链
# 名单行: 台名,py://sztv.py?id=AxeFRth
import sys, json, base64, hashlib, time
from urllib.parse import parse_qs
try:
    import requests
except Exception:
    requests = None
sys.path.append('..')
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider:
        def __init__(self): pass

UA = 'Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Mobile Safari/537.36'
REFERER = 'https://www.sztv.com.cn/'
SIGN_K = 'ejow6p6p6hmrm9g96beh2knecdq5kyw9bp0zxyg7'
# (台名, liveId) 电视台，广播不要
CHANNELS = [
    ('深圳卫视4K', 'R77mK1v'),
    ('深圳卫视', 'AxeFRth'),
    ('深圳都市', 'ZwxzUXr'),
    ('深圳电视剧', '4azbkoY'),
    ('深圳少儿', '1SIQj6s'),
    ('移动电视', 'wDF6KJ3'),
    ('宜和购物', 'BJ5u5k2'),
    ('国际频道', 'sztvgjpd'),
]

def _proxies():
    for p in ('files/site_proxy.txt', '../files/site_proxy.txt'):
        try:
            v = open(p).read().strip()
            if v:
                return {'http': v, 'https': v}
        except Exception:
            pass
    return None

def _get(url):
    h = {'User-Agent': UA, 'Referer': REFERER}
    if requests is not None:
        r = requests.get(url, headers=h, proxies=_proxies(), timeout=15)
        r.raise_for_status()
        return r.text
    import urllib.request
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode('utf-8', 'ignore')

def _z(a):
    b = len(a) - len(a) // 2
    a = a[b:] + a[:b]
    return base64.b64decode(a[::-1]).decode()

def _sign(path):
    c = format(int((time.time() * 1000 + 7200000) // 1000), 'x')
    return '?sign=%s&t=%s' % (hashlib.md5((SIGN_K + path + c).encode()).hexdigest(), c)

def play(params):
    q = parse_qs(params or '')
    live = (q.get('id') or ['AxeFRth'])[0]
    t = int(time.time())
    token = hashlib.md5(('%d%scutvLiveStream|Dream2017' % (t, live)).encode()).hexdigest()
    raw = _get('https://hls-api.sztv.com.cn/getCutvHlsLiveKey?t=%d&id=%s&token=%s&at=1'
               % (t, live, token))
    aa = _z(json.loads(raw))
    path = '/%s/500/%s.m3u8' % (live, aa)
    url = 'https://sztv-live.sztv.com.cn' + path + _sign(path)
    return {'url': url, 'header': {'User-Agent': UA, 'Referer': REFERER}}

def channels():
    return [{'name': n, 'params': 'id=%s' % i} for n, i in CHANNELS]

class Spider(BaseSpider):
    def getName(self): return '深圳广播电影电视集团'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'live', 'type_name': '直播频道'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': c['params'], 'vod_name': c['name'], 'vod_pic': '', 'vod_remarks': ''}
                for c in channels()]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        name = next((c['name'] for c in channels() if c['params'] == ids[0]), ids[0])
        return {'list': [{'vod_id': ids[0], 'vod_name': name, 'vod_play_from': 'sztv',
                          'vod_play_url': name + '$' + ids[0]}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': c['params'], 'vod_name': c['name']}
                         for c in channels() if key in c['name']]}
    def playerContent(self, flag, id, vipFlags):
        r = play(id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'], 'header': r['header']}
