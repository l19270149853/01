# -*- coding: utf-8 -*-
# 吉林广播电视台 jlntv Py 源（龙直播 play/channels + 影视 class Spider 双接口）
# 机制（2026-12-31 实测）:
#   官网 www.jlntv.cn/tv 的 /api/broadcast/list 不回流址，
#   客户端接口 https://clientapi.jlntv.cn/broadcast/list?page=1&size=10000&type=1
#   响应是 XXTEA 加密的 base64 字符串（与内蒙古台同一 SaaS 平台），
#   key 在前端 JS 里写死，解密后 JSON: data[] 每台 title + data.streamUrl。
#   签名地址现取。只电视台 15 台（type=1），广播不要：
#   省级 6 台（吉林卫视/都市/生活/影视/乡村/综艺·文化）master 标 1920x1080；
#   地市 9 台（长春综合/吉林/四平/辽源/通化/白山/白城/松原新闻综合/延边卫视）
#   stream2 sd 线，抽测长春 720x576、延边 960x540、通化 1920x1080。
#   经电信代理逐台列表 200 含分片。
# 名单行: 台名,py://jlntv.py?id=2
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

UA = 'Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
REFERER = 'https://www.jlntv.cn/tv?id=104'
API = 'https://clientapi.jlntv.cn/broadcast/list?page=1&size=10000&type=1'
KEY = b'5b28bae827e651b3'
# (台名, id) 写死兜底，channels() 现拉优先
CHANNELS = [
    ('吉林卫视', 2),
    ('都市频道', 3),
    ('生活频道', 4),
    ('影视频道', 5),
    ('乡村频道', 6),
    ('综艺·文化频道', 8),
    ('长春综合', 31),
    ('吉林新闻综合', 23),
    ('四平新闻综合', 24),
    ('辽源新闻综合', 25),
    ('通化新闻综合', 26),
    ('白山新闻综合', 29),
    ('白城新闻综合', 27),
    ('松原新闻综合', 28),
    ('延边卫视', 22),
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
    h = {'User-Agent': UA, 'Referer': REFERER}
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
        dd = r.get('data') or {}
        url = (dd.get('streamUrl') or '').strip()
        if dd.get('id') and '.m3u8' in url:
            out.append((r.get('title') or str(dd['id']), dd['id'], url))
    if not out:
        raise Exception('jlntv empty list: %s' % str(d)[:200])
    return out

def play(params):
    q = parse_qs(params or '')
    cid = (q.get('id') or ['2'])[0]
    for name, i, url in _fetch_list():
        if str(i) == str(cid):
            return {'url': url, 'header': {'User-Agent': UA, 'Referer': REFERER}}
    raise Exception('jlntv channel not found: %s' % cid)

def channels():
    try:
        return [{'name': n, 'params': 'id=%s' % i} for n, i, u in _fetch_list()]
    except Exception:
        return [{'name': n, 'params': 'id=%s' % i} for n, i in CHANNELS]

class Spider(BaseSpider):
    def getName(self): return '吉林广播电视台'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'live', 'type_name': '直播频道'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': c['params'], 'vod_name': c['name'], 'vod_pic': '', 'vod_remarks': ''}
                for c in channels()]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        name = next((c['name'] for c in channels() if c['params'] == ids[0]), ids[0])
        return {'list': [{'vod_id': ids[0], 'vod_name': name, 'vod_play_from': 'jlntv',
                          'vod_play_url': name + '$' + ids[0]}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': c['params'], 'vod_name': c['name']}
                         for c in channels() if key in c['name']]}
    def playerContent(self, flag, id, vipFlags):
        r = play(id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'], 'header': r['header']}
