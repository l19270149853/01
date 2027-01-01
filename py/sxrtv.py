# -*- coding: utf-8 -*-
# 山西广播电视台 sxrtv Py 源（龙直播 play/channels + 影视 class Spider 双接口）
# 机制（2026-12-31 经电信代理实测，沙箱直连被 WAF 410 拦）:
#   省级台: tidePlayer dream=2 动态流名，按 cid+当天日期算出
#     https://livehhhttps.sxrtv.com/lsdream/<cid>/<码率>/<动态名>.m3u8
#     动态名每天变，必须现算，不能抽静态地址。
#   地市台: GET https://dyhhplus.sxrtv.com/tapi/custom/huawei_live_secret.jsp?itemId=<id>
#     -> {"code":200,"data":{"address":"https://citymlive.sxrtv.com/live/xxx.m3u8?hwSecret=..&hwTime=.."}}
#     签名地址会过期，必须现取。
# 广告过滤: 两路都是官方直播流直链，无广告接口/前贴，只校验 m3u8 含分片。
# 名单行: 台名,plive://链?u=py://sxrtv.py?cid=q8RVWgs  (地市台 ?item=11)
import os, sys, json, datetime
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
REFERER = 'https://www.sxrtv.com/tv/'
# (台名, cid, 码率) 省级台
PROVINCE = [
    ('山西卫视', 'q8RVWgs', 1000),
    ('黄河电视台', 'lce1mC4', 800),
    ('山西经济与科技', '4j01KWX', 800),
    ('山西影视', 'Md571Kv', 800),
    ('山西社会与法治', 'p4y5do9', 500),
    ('山西文体生活', 'agmpyEk', 800),
]
# (台名, itemId) 地市台
CITY = [
    ('太原1', 11), ('朔州1', 6), ('忻州综合', 3), ('阳泉新闻综合', 9),
    ('吕梁1', 1), ('晋中综合', 5), ('长治1', 8), ('晋城新闻综合', 7),
    ('临汾1', 2), ('运城1', 4),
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

def _b36(n):
    d = '0123456789abcdefghijklmnopqrstuvwxyz'
    s = ''
    while n:
        s = d[n % 36] + s
        n //= 36
    return s or '0'

def _dyn_name(cid):
    # tidePlayer jt() 新 key 算法移植: cid + 当天(东八区)日期
    tz = datetime.timezone(datetime.timedelta(hours=8))
    now = datetime.datetime.now(tz)
    a = int(datetime.datetime(now.year, now.month, now.day, tzinfo=tz).timestamp() * 1000)
    b, g, d = -1, 0, 0
    for ch in cid:
        c = ord(ch)
        d += c
        if b != -1:
            g += b - c
        b = c
    d += g
    l, p = _b36(d), _b36(a)
    s = sum(ord(c) for c in p)
    p = p[5:] + p[:5]
    c = abs(s - d)
    p = l[::-1] + p
    u, h = p[:4], p[4:]
    f = ((now.weekday() + 1) % 7) % 2  # JS getDay(): 周日=0
    v = []
    for r in range(len(cid)):
        if r % 2 == f:
            v.append(p[r % len(p)])
        else:
            w = cid[r - 1] if r > 0 else ''
            if w:
                m = u.find(w)
                v.append(w if m == -1 else h[m])
            else:
                v.append(u[r])
    return (_b36(c)[::-1] + ''.join(v))[:len(cid)]

def play(params):
    q = parse_qs(params or '')
    header = {'User-Agent': UA, 'Referer': REFERER}
    item = (q.get('item') or [''])[0]
    if item:
        txt = _get('https://dyhhplus.sxrtv.com/tapi/custom/huawei_live_secret.jsp?itemId='
                   + quote(item, safe=''))
        d = json.loads(txt[txt.find('{'):])
        url = ((d.get('data') or {}).get('address') or '')
        if d.get('code') != 200 or '.m3u8' not in url:
            raise Exception('sxrtv city no stream: %s' % txt[:200])
        return {'url': url, 'header': header}
    cid = (q.get('cid') or ['q8RVWgs'])[0]
    rate = (q.get('rate') or [''])[0]
    if not rate:
        rate = str(next((r for n, c, r in PROVINCE if c == cid), 800))
    url = 'https://livehhhttps.sxrtv.com/lsdream/%s/%s/%s.m3u8' % (cid, rate, _dyn_name(cid))
    return {'url': url, 'header': header}

def channels():
    out = [{'name': n, 'params': 'cid=' + c} for n, c, r in PROVINCE]
    out += [{'name': n, 'params': 'item=%d' % i} for n, i in CITY]
    return out

class Spider(BaseSpider):
    def getName(self): return '山西广播电视台'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'live', 'type_name': '直播频道'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': c['params'], 'vod_name': c['name'], 'vod_pic': '', 'vod_remarks': ''}
                for c in channels()]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        name = next((c['name'] for c in channels() if c['params'] == ids[0]), ids[0])
        return {'list': [{'vod_id': ids[0], 'vod_name': name, 'vod_play_from': 'sxrtv',
                          'vod_play_url': name + '$' + ids[0]}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': c['params'], 'vod_name': c['name']}
                         for c in channels() if key in c['name']]}
    def playerContent(self, flag, id, vipFlags):
        r = play(id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'], 'header': r['header']}
