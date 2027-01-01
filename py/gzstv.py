# -*- coding: utf-8 -*-
# 贵州广播电视台 gzstv Py 源（龙直播 play/channels + 影视 class Spider 双接口）
# 机制（2026-12-31 经电信代理实测）:
#   GET https://api.gzstv.com/v1/tv/<ch01..ch06,ch09>/
#     -> {"title":..,"stream_url":"https://9bwaz8y2.gzstv.com/live/CH01_lo.m3u8?txSecret=..&txTime=.."}
#   签名地址现取；网页播放器无清晰度选项，接口只有 _lo 一档
#   （_hd/_720/_hi 等变体经代理全 403，签名绑路径），
#   贵州卫视 1024x576，其余台 640x360。
#   贵州卫视4K: 2026-12-18 开播的 4K 超高清频道测试流
#     https://gc6b9g2jvpee.gzstv.com/live/20261203zbtest_4K.m3u8
#     HEVC 3840x2160，抓帧台标「贵州卫视 4K超高清」确认，免签名。
#     流名带 zbtest，官方随时可能改名/关停，失效就用 576 线。
# 名单行: 台名,py://gzstv.py?ch=ch01  (4K: ?ch=4k)
import sys, json
from urllib.parse import parse_qs, quote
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
REFERER = 'https://www.gzstv.com/tv/ch01'
API = 'https://api.gzstv.com/v1/tv/%s/'
URL_4K = 'https://gc6b9g2jvpee.gzstv.com/live/20261203zbtest_4K.m3u8'
# (台名, ch)
CHANNELS = [
    ('贵州卫视4K', '4k'),
    ('贵州卫视', 'ch01'),
    ('贵州公共', 'ch02'),
    ('贵州影视文艺', 'ch03'),
    ('贵州大众生活', 'ch04'),
    ('贵州生态乡村', 'ch05'),
    ('贵州科教健康', 'ch06'),
    ('贵州经济', 'ch09'),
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

def play(params):
    q = parse_qs(params or '')
    ch = (q.get('ch') or ['ch01'])[0]
    header = {'User-Agent': UA, 'Referer': REFERER}
    if ch == '4k':
        return {'url': URL_4K, 'header': header}
    d = json.loads(_get(API % quote(ch, safe='')))
    url = d.get('stream_url') or ''
    if '.m3u8' not in url:
        raise Exception('gzstv no stream: %s' % str(d)[:200])
    return {'url': url, 'header': header}

def channels():
    return [{'name': n, 'params': 'ch=' + c} for n, c in CHANNELS]

class Spider(BaseSpider):
    def getName(self): return '贵州广播电视台'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'live', 'type_name': '直播频道'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': c['params'], 'vod_name': c['name'], 'vod_pic': '', 'vod_remarks': ''}
                for c in channels()]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        name = next((c['name'] for c in channels() if c['params'] == ids[0]), ids[0])
        return {'list': [{'vod_id': ids[0], 'vod_name': name, 'vod_play_from': 'gzstv',
                          'vod_play_url': name + '$' + ids[0]}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': c['params'], 'vod_name': c['name']}
                         for c in channels() if key in c['name']]}
    def playerContent(self, flag, id, vipFlags):
        r = play(id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'], 'header': r['header']}
