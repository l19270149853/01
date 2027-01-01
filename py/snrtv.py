# -*- coding: utf-8 -*-
# 陕西广播电视台 snrtv Py 源（龙直播 play/channels + 影视 class Spider 双接口）
# 机制（2026-12-31 实测）:
#   直播页 http://live.snrtv.com/ 频道表不在页面里，在
#   http://toutiao.cnwest.com/static/v1/group/stream.js
#   var sTV / sRadio 两串密文，CryptoJS AES-128-CBC ZeroPadding：
#   key=sTV[:16] iv=sRadio[:16] 密文=base64(sTV[16:])，解密 JSON
#   sxbc 组每台 name + m3u8（stream.snrtv.com/sxbc-<台>-<随机串>.m3u8，
#   随机串会换，所以 py 现取解密，不抽静态地址）。
#   共 11 条：8 台有流（陕西卫视/农林卫视/新闻资讯/都市青春/银龄/
#   秦腔/体育休闲/移动电视，经电信代理逐台列表 200 含分片）；
#   影视频道 m3u8 空（网页点开跳官网）、乐家购物/陕西卫视备用线 404，
#   这 3 条不进名单。
#   清晰度：只有一档，抽测陕西卫视/新闻资讯/农林卫视均 H.264 720x404，
#   _hd/_720/_1080 等变体全 404，无高清档。
# 名单行: 台名,py://snrtv.py?ch=star
import sys, json, base64, re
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

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
REFERER = 'http://live.snrtv.com/'
STREAM_JS = 'http://toutiao.cnwest.com/static/v1/group/stream.js'
# (台名, ch) 写死兜底，play 现拉 stream.js 解密优先
CHANNELS = [
    ('陕西卫视', 'star'),
    ('农林卫视', 'nl'),
    ('陕西新闻资讯', '1'),
    ('陕西都市青春', '2'),
    ('陕西银龄频道', '3'),
    ('陕西秦腔频道', '5'),
    ('陕西体育休闲', '7'),
    ('陕西移动电视', '11'),
]
FALLBACK = {
    'star': 'http://stream.snrtv.com/sxbc-star-cjwIP9.m3u8',
    'nl': 'http://stream.snrtv.com/sxbc-nl-coFUV7.m3u8',
    '1': 'http://stream.snrtv.com/sxbc-1-fjzFJX.m3u8',
    '2': 'http://stream.snrtv.com/sxbc-2-chEGHR.m3u8',
    '3': 'http://stream.snrtv.com/sxbc-3-jlHLPT.m3u8',
    '5': 'http://stream.snrtv.com/sxbc-5-ahjU67.m3u8',
    '7': 'http://stream.snrtv.com/sxbc-7-drBQT0.m3u8',
    '11': 'http://stream.snrtv.com/sxbc-yd-quvU49.m3u8',
}

# ---- AES-128 解密（纯 Python，与前端 CryptoJS 同算法）----
def _gf_mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a = ((a << 1) ^ 0x11B) & 0xFF if a & 0x80 else a << 1
        b >>= 1
    return r
def _sboxes():
    sbox = [0] * 256
    for i in range(256):
        inv = 0
        if i:
            inv = 1
            for _ in range(254): inv = _gf_mul(inv, i) if _ else i
            # inv = i^254
            inv, base, e = 1, i, 254
            while e:
                if e & 1: inv = _gf_mul(inv, base)
                base = _gf_mul(base, base); e >>= 1
        s = inv
        for sh in (1, 2, 3, 4):
            s ^= ((inv << sh) | (inv >> (8 - sh))) & 0xFF
        sbox[i] = (s ^ 0x63) & 0xFF
    inv_sbox = [0] * 256
    for i, v in enumerate(sbox): inv_sbox[v] = i
    return sbox, inv_sbox
_SBOX, _INV_SBOX = _sboxes()
_RCON = [1, 2, 4, 8, 16, 32, 64, 128, 27, 54]
def _expand_key(key):
    w = list(key)
    for i in range(4, 44):
        t = w[(i - 1) * 4:i * 4]
        if i % 4 == 0:
            t = [_SBOX[t[1]] ^ _RCON[i // 4 - 1], _SBOX[t[2]], _SBOX[t[3]], _SBOX[t[0]]]
        w += [w[(i - 4) * 4 + j] ^ t[j] for j in range(4)]
    return w
def _decrypt_block(block, w):
    s = [block[i] ^ w[160 + i] for i in range(16)]
    for rnd in range(9, 0, -1):
        s = [_INV_SBOX[s[(i % 4) + 4 * ((i // 4 - i % 4) % 4)]] for i in range(16)]
        s = [s[i] ^ w[rnd * 16 + i] for i in range(16)]
        out = [0] * 16
        for c in range(4):
            a = s[c * 4:c * 4 + 4]
            out[c * 4 + 0] = _gf_mul(a[0], 14) ^ _gf_mul(a[1], 11) ^ _gf_mul(a[2], 13) ^ _gf_mul(a[3], 9)
            out[c * 4 + 1] = _gf_mul(a[0], 9) ^ _gf_mul(a[1], 14) ^ _gf_mul(a[2], 11) ^ _gf_mul(a[3], 13)
            out[c * 4 + 2] = _gf_mul(a[0], 13) ^ _gf_mul(a[1], 9) ^ _gf_mul(a[2], 14) ^ _gf_mul(a[3], 11)
            out[c * 4 + 3] = _gf_mul(a[0], 11) ^ _gf_mul(a[1], 13) ^ _gf_mul(a[2], 9) ^ _gf_mul(a[3], 14)
        s = out
    s = [_INV_SBOX[s[(i % 4) + 4 * ((i // 4 - i % 4) % 4)]] for i in range(16)]
    return bytes(s[i] ^ w[i] for i in range(16))
def _aes_cbc_decrypt(key, iv, data):
    w = _expand_key(key)
    out, prev = b'', iv
    for i in range(0, len(data), 16):
        blk = data[i:i + 16]
        dec = _decrypt_block(blk, w)
        out += bytes(dec[j] ^ prev[j] for j in range(16))
        prev = blk
    return out.rstrip(b'\x00')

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

def _fetch_map():
    js = _get(STREAM_JS)
    s_tv = re.search(r'sTV="([^"]+)"', js).group(1)
    s_radio = re.search(r'sRadio="([^"]+)"', js).group(1)
    plain = _aes_cbc_decrypt(s_tv[:16].encode(), s_radio[:16].encode(),
                             base64.b64decode(s_tv[16:]))
    return json.loads(plain.decode('utf-8'))['sxbc']

def play(params):
    q = parse_qs(params or '')
    ch = (q.get('ch') or ['star'])[0]
    header = {'User-Agent': UA, 'Referer': REFERER}
    try:
        url = (_fetch_map().get(ch) or {}).get('m3u8') or ''
    except Exception:
        url = ''
    if '.m3u8' not in url:
        url = FALLBACK.get(ch, '')
    if '.m3u8' not in url:
        raise Exception('snrtv no stream ch=%s' % ch)
    return {'url': url, 'header': header}

def channels():
    return [{'name': n, 'params': 'ch=' + c} for n, c in CHANNELS]

class Spider(BaseSpider):
    def getName(self): return '陕西广播电视台'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'live', 'type_name': '直播频道'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': c['params'], 'vod_name': c['name'], 'vod_pic': '', 'vod_remarks': ''}
                for c in channels()]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        name = next((c['name'] for c in channels() if c['params'] == ids[0]), ids[0])
        return {'list': [{'vod_id': ids[0], 'vod_name': name, 'vod_play_from': 'snrtv',
                          'vod_play_url': name + '$' + ids[0]}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': c['params'], 'vod_name': c['name']}
                         for c in channels() if key in c['name']]}
    def playerContent(self, flag, id, vipFlags):
        r = play(id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'], 'header': r['header']}
