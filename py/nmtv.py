# -*- coding: utf-8 -*-
# 内蒙古广播电视台 nmtv Py 源（龙直播 play/channels + 影视 class Spider 双接口）
# 机制（2026-12-31 实测）:
#   官网 www.nmtv.cn/tv 是 Vue SPA，接口在 https://btrm.btzm.top/api
#   GET /broadcast/list?type=1&page=1&size=50
#   头: Client-Type: web / App-Version: 3.1.0
#   响应是 XXTEA 加密的 base64 字符串，key 在前端 JS 里写死，
#   解密后 JSON: data[] 每台 title + data.streamUrl
#     https://livestream-bt.nmtv.cn/nmtv/<id>general.m3u8?txSecret=..&txTime=..&token=..
#   签名地址现取。共 20 台（省级 8 + 盟市 12），
#   抽测内蒙古卫视/新闻综合/呼和浩特/赤峰均为 H.264 1920x1080。
#   巴彦淖尔列表接口有台、流 404（源站暂无流），保留行待恢复。
# 名单行: 台名,py://nmtv.py?id=3845522
import sys, json, base64, struct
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
REFERER = 'https://www.nmtv.cn/tv'
API = 'https://btrm.btzm.top/api/broadcast/list?type=1&page=1&size=50'
KEY = b'5b28bae827e651b3'
# (台名, id) 写死兜底，channels() 现拉优先
CHANNELS = [
    ('内蒙古卫视', 3845522),
    ('内蒙古蒙古语卫视', 2315),
    ('内蒙古新闻综合', 2316),
    ('内蒙古经济生活', 2317),
    ('内蒙古少儿频道', 2318),
    ('内蒙古文体娱乐', 2319),
    ('内蒙古农牧频道', 2320),
    ('内蒙古蒙古语文化频道', 2321),
    ('呼和浩特', 2331),
    ('包头', 2358),
    ('乌海', 2355),
    ('赤峰', 2351),
    ('呼伦贝尔', 2356),
    ('兴安盟', 2357),
    ('通辽', 2353),
    ('锡林郭勒', 2346),
    ('乌兰察布', 2354),
    ('鄂尔多斯', 2349),
    ('巴彦淖尔', 2348),
    ('阿拉善', 2347),
]

# ---- XXTEA（与前端 JS 同算法）----
_DELTA = 0x9E3779B9
def _mx(s, y, z, p, e, k):
    return (((z >> 5) ^ (y << 2)) + ((y >> 3) ^ (z << 4))) ^ ((s ^ y) + (k[(p & 3) ^ e] ^ z))
def _words(b, inc):
    n = len(b)
    v = list(struct.unpack('<%dI' % ((n + 3) // 4), b + b'\0' * ((4 - n % 4) % 4)))
    if inc:
        v.append(n)
    return v
def _decrypt(data, key=KEY):
    if not data:
        return b''
    v = _words(data, False)
    k = _words(key, False)
    k += [0] * (4 - len(k))
    n = len(v) - 1
    y = v[0]
    q = 6 + 52 // (n + 1)
    s = (q * _DELTA) & 0xffffffff
    while s:
        e = (s >> 2) & 3
        for p in range(n, 0, -1):
            z = v[p - 1]
            v[p] = (v[p] - _mx(s, y, z, p, e, k)) & 0xffffffff
            y = v[p]
        z = v[n]
        v[0] = (v[0] - _mx(s, y, z, 0, e, k)) & 0xffffffff
        y = v[0]
        s = (s - _DELTA) & 0xffffffff
    b = struct.pack('<%dI' % len(v), *[x & 0xffffffff for x in v])
    return b[:v[-1]]

def _proxies():
    for p in ('files/site_proxy.txt', '../files/site_proxy.txt'):
        try:
            v = open(p).read().strip()
            if v:
                return {'http': v, 'https': v}
        except Exception:
            pass
    return None

def _fetch_list():
    h = {'User-Agent': UA, 'Referer': REFERER,
         'Client-Type': 'web', 'App-Version': '3.1.0',
         'Content-Type': 'application/json'}
    if requests is not None:
        r = requests.get(API, headers=h, proxies=_proxies(), timeout=15)
        r.raise_for_status()
        raw = r.text
    else:
        import urllib.request
        req = urllib.request.Request(API, headers=h)
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read().decode('utf-8', 'ignore')
    d = json.loads(raw)
    if isinstance(d, str) and len(d) > 50:
        d = json.loads(_decrypt(base64.b64decode(d)).decode('utf-8'))
    rows = d.get('data') or []
    out = []
    for r in rows:
        url = ((r.get('data') or {}).get('streamUrl') or '').strip()
        if r.get('id') and '.m3u8' in url:
            out.append((r.get('title') or str(r['id']), r['id'], url))
    if not out:
        raise Exception('nmtv empty list: %s' % str(d)[:200])
    return out

def play(params):
    q = parse_qs(params or '')
    cid = (q.get('id') or ['3845522'])[0]
    for name, i, url in _fetch_list():
        if str(i) == str(cid):
            return {'url': url, 'header': {'User-Agent': UA, 'Referer': REFERER}}
    raise Exception('nmtv channel not found: %s' % cid)

def channels():
    try:
        return [{'name': n, 'params': 'id=%s' % i} for n, i, u in _fetch_list()]
    except Exception:
        return [{'name': n, 'params': 'id=%s' % i} for n, i in CHANNELS]

class Spider(BaseSpider):
    def getName(self): return '内蒙古广播电视台'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'live', 'type_name': '直播频道'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': c['params'], 'vod_name': c['name'], 'vod_pic': '', 'vod_remarks': ''}
                for c in channels()]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        name = next((c['name'] for c in channels() if c['params'] == ids[0]), ids[0])
        return {'list': [{'vod_id': ids[0], 'vod_name': name, 'vod_play_from': 'nmtv',
                          'vod_play_url': name + '$' + ids[0]}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': c['params'], 'vod_name': c['name']}
                         for c in channels() if key in c['name']]}
    def playerContent(self, flag, id, vipFlags):
        r = play(id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'], 'header': r['header']}
