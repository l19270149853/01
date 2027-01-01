# -*- coding: utf-8 -*-
# 山东广播电视台齐鲁网 iqilu Py 源（龙直播 play/channels + 影视 class Spider 双接口）
# 机制（2027-01-01 实测）:
#   直播页 https://v.iqilu.com/live/<频道>/，页内 _pdCid 为频道标记
#   取流（官网 time-shifting-local.js 同款）:
#     1) GET https://feiying.litenews.cn/api/v1/auth/pulse
#        回 {code:1,data:{a,b}}，a/b 均为 16 字符
#     2) POST https://feiying.litenews.cn/api/v1/auth/exchange?t=<毫秒>
#        &s=md5(_pdCid+毫秒+b)，Content-Type: text/plain
#        body = base64(AES-128-CBC/PKCS7(key=a, iv='0'*16,
#               '{"channelMark":"<_pdCid>"}'))
#     3) 响应同法解密得 {code:1,data:"https://tstreamlive302.iqilu.com/
#        <id>/<hash>/playlist.m3u8?k=...&t=..."}，签名地址现取不抽静态
#   电视 9 台（广播不进名单）；国际/居家购物页已死不进
#   清晰度抽测: 山东卫视/少儿 1920x1080，齐鲁/体育休闲 960x540
#   （新闻/生活/综艺/农科/文旅列表含分片验通，分辨率待手机验）
#   pulse 被 EdgeOne 567 拦 Python 指纹（境内手机 requests 也挂，
#   非境外问题，2027-01-01 用户实测）；App 接口无签名 stream 手机
#   直连也 403（同日日志）。但用户手机网页 v.iqilu.com 还在播:
#   网页走 pulse/exchange 签名流 + 浏览器指纹。修法: py 直调播放器
#   Java OkHttp（PythonHttp，安卓 Conscrypt 指纹近浏览器）打
#   pulse/exchange 拿网页同款签名流，候选排第一；App 三线靠后。
#   自测也先 Java 拉（urllib 指纹会被 CDN 403 误杀）。
#   带链行有代理环境时不用 Java（会绕链），退回 requests/urllib。
#   a/b 缓存 30 分钟（iqilu_cache.json），exchange 失败强制刷新。
# 名单行: 台名,py://iqilu.py?id=24581
import sys, json, base64, hashlib, time, os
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
REFERER = 'https://v.iqilu.com/live/sdtv/'
API = 'https://feiying.litenews.cn/api/'
# (台名, _pdCid) 电视台，广播不要
CHANNELS = [
    ('山东卫视', '24581'),
    ('齐鲁频道', '24584'),
    ('新闻频道', '24602'),
    ('体育休闲频道', '24587'),
    ('生活频道', '24596'),
    ('综艺频道', '24593'),
    ('农科频道', '24599'),
    ('文旅频道', '24590'),
    ('少儿频道', '24605'),
]

# ---- AES-128 加解密（纯 Python，与前端 CryptoJS 同算法）----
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
def _encrypt_block(block, w):
    s = [block[i] ^ w[i] for i in range(16)]
    for rnd in range(1, 10):
        s = [_SBOX[s[(i % 4) + 4 * ((i // 4 + i % 4) % 4)]] for i in range(16)]
        out = [0] * 16
        for c in range(4):
            a = s[c * 4:c * 4 + 4]
            out[c * 4 + 0] = _gf_mul(a[0], 2) ^ _gf_mul(a[1], 3) ^ a[2] ^ a[3]
            out[c * 4 + 1] = a[0] ^ _gf_mul(a[1], 2) ^ _gf_mul(a[2], 3) ^ a[3]
            out[c * 4 + 2] = a[0] ^ a[1] ^ _gf_mul(a[2], 2) ^ _gf_mul(a[3], 3)
            out[c * 4 + 3] = _gf_mul(a[0], 3) ^ a[1] ^ a[2] ^ _gf_mul(a[3], 2)
        s = [out[i] ^ w[rnd * 16 + i] for i in range(16)]
    s = [_SBOX[s[(i % 4) + 4 * ((i // 4 + i % 4) % 4)]] for i in range(16)]
    return bytes(s[i] ^ w[160 + i] for i in range(16))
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
_IV = b'0' * 16
def _aes_encrypt_b64(key, text):
    data = text.encode('utf-8')
    pad = 16 - len(data) % 16
    data += bytes([pad]) * pad
    w = _expand_key(key)
    out, prev = b'', _IV
    for i in range(0, len(data), 16):
        blk = bytes(data[i + j] ^ prev[j] for j in range(16))
        prev = _encrypt_block(blk, w)
        out += prev
    return base64.b64encode(out).decode()
def _aes_decrypt_b64(key, b64):
    data = base64.b64decode(b64)
    w = _expand_key(key)
    out, prev = b'', _IV
    for i in range(0, len(data), 16):
        blk = data[i:i + 16]
        dec = _decrypt_block(blk, w)
        out += bytes(dec[j] ^ prev[j] for j in range(16))
        prev = blk
    return out[:-out[-1]].decode('utf-8')

def _proxies():
    for p in ('files/site_proxy.txt', '../files/site_proxy.txt'):
        try:
            v = open(p).read().strip()
            if v:
                return {'http': v, 'https': v}
        except Exception:
            pass
    return None

def _has_proxy():
    if _proxies():
        return True
    return any(os.environ.get(k) for k in
               ('https_proxy', 'HTTPS_PROXY', 'http_proxy', 'HTTP_PROXY',
                'all_proxy', 'ALL_PROXY'))

def _java_req(method, url, headers, data=None):
    # 直调播放器 Java OkHttp: 安卓 TLS 指纹近浏览器, 过 EdgeOne 的
    # Python 指纹拦截 (pulse 567)。带链时 Java 会绕链, 不用。
    # 沙箱/影视无此 Java 类时回 None 走原路。
    if _has_proxy():
        return None
    try:
        from com.undcover.freedom.pyramid import PythonHttp
    except Exception:
        return None
    try:
        raw = PythonHttp.request(method, url,
                                 json.dumps(headers, ensure_ascii=False),
                                 data or '', True)
        p = json.loads(str(raw))
    except Exception:
        return None
    if 'error' in p:
        return None
    return int(p.get('status_code', 0)), p.get('text', '')

def _req(method, url, data=None):
    h = {'User-Agent': UA, 'Referer': REFERER, 'Origin': 'https://v.iqilu.com',
         'Accept': '*/*', 'Accept-Language': 'zh-CN,zh;q=0.9',
         'Sec-Fetch-Dest': 'empty', 'Sec-Fetch-Mode': 'cors',
         'Sec-Fetch-Site': 'cross-site'}
    if data is not None:
        h['Content-Type'] = 'text/plain'
    jr = _java_req(method, url, h, data)
    if jr is not None:
        if jr[0] < 200 or jr[0] >= 300:
            raise Exception('HTTP %s %s' % (jr[0], url))
        return jr[1]
    if requests is not None:
        r = requests.request(method, url, headers=h, data=data,
                             proxies=_proxies(), timeout=15)
        r.raise_for_status()
        return r.text
    import urllib.request
    req = urllib.request.Request(url, headers=h,
                                 data=data.encode() if data else None,
                                 method=method)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode('utf-8', 'ignore')

_CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'iqilu_cache.json')

def _cache_load():
    try:
        return json.load(open(_CACHE))
    except Exception:
        return {}

def _cache_save(d):
    try:
        json.dump(d, open(_CACHE, 'w'))
    except Exception:
        pass

def _pulse(force=False):
    d = _cache_load()
    p = d.get('pulse') or {}
    # a/b 复用 30 分钟，少打 pulse 防限流；exchange 失败会强制刷新
    if not force and p.get('a') and time.time() - p.get('ts', 0) < 1800:
        return p['a'], p['b']
    last = None
    for wait in (0, 2, 5):
        if wait:
            time.sleep(wait)
        try:
            pulse = json.loads(_req('GET', API + 'v1/auth/pulse'))
            a, b = pulse['data']['a'], pulse['data']['b']
            d['pulse'] = {'a': a, 'b': b, 'ts': time.time()}
            _cache_save(d)
            return a, b
        except Exception as e:
            last = e
            if '567' not in str(e):
                raise
    raise Exception('iqilu pulse 567 被 EdgeOne 拦 (%s)' % last)

def _exchange(cid, a, b):
    t = int(time.time() * 1000)
    s = hashlib.md5((cid + str(t) + b).encode()).hexdigest()
    body = _aes_encrypt_b64(a.encode(), json.dumps(
        {'channelMark': cid}, separators=(',', ':')))
    resp = _req('POST', '%sv1/auth/exchange?t=%d&s=%s' % (API, t, s), body)
    data = json.loads(_aes_decrypt_b64(a.encode(), resp.strip()))
    return data.get('data') or ''


APP_API = 'https://app.litenews.cn/v1/app/play/tv/live?orgid=21'
_NAME_BY_CID = dict((i, n) for n, i in CHANNELS)

def _app_streams(cid):
    # App 接口每台三条: stream / s4KStream / reviewStream，全收作候选
    name = _NAME_BY_CID.get(cid)
    if not name:
        return []
    h = {'User-Agent': UA}
    jr = _java_req('GET', APP_API, h)
    if jr is not None and jr[0] == 200:
        data = json.loads(jr[1]).get('data') or []
    elif requests is not None:
        r = requests.get(APP_API, headers=h, proxies=_proxies(), timeout=15)
        r.raise_for_status()
        data = r.json().get('data') or []
    else:
        import urllib.request
        req = urllib.request.Request(APP_API, headers=h)
        data = json.loads(urllib.request.urlopen(req, timeout=15).read().decode('utf-8', 'ignore')).get('data') or []
    for c in data:
        if c.get('name') == name:
            out = []
            for k in ('stream', 's4KStream', 'reviewStream'):
                v = c.get(k) or ''
                if '.m3u8' in v and v not in out:
                    out.append(v)
            return out
    return []

def _raw_get(url, header, timeout=10):
    # 自测先 Java OkHttp 直拉 (安卓指纹, 同网页/EXO 通道);
    # 无 Java 时 urllib, 不走 requests: 播放器给 requests 打了 Java
    # 兜底补丁, CDN 回403时 Java 兜底回400且 400<403 被取小,
    # 真状态被盖成400。链代理从环境变量读。
    jr = _java_req('GET', url, header)
    if jr is not None:
        return jr[0], jr[1][:65536]
    import urllib.request, urllib.error
    req = urllib.request.Request(url, headers=header)
    px = _proxies()
    if not px:
        for k in ('https_proxy', 'HTTPS_PROXY', 'http_proxy', 'HTTP_PROXY'):
            v = os.environ.get(k)
            if v:
                px = {'http': v, 'https': v}
                break
    opener = (urllib.request.build_opener(urllib.request.ProxyHandler(px))
              if px else urllib.request.build_opener())
    try:
        with opener.open(req, timeout=timeout) as resp:
            return resp.status, resp.read(65536).decode('utf-8', 'ignore')
    except urllib.error.HTTPError as e:
        return e.code, ''

def _probe(url, header):
    # 同出口自测：列表200含分片 + 首分片能拉，才算能播
    from urllib.parse import urljoin
    try:
        code, text = _raw_get(url, header, timeout=10)
    except Exception as e:
        return 'ERR %s' % e
    if code != 200 or '#EXTM3U' not in text:
        return code
    seg = [l.strip() for l in text.splitlines()
           if l.strip() and not l.startswith('#')]
    if not seg:
        return '空列表'
    h = dict(header)
    h['Range'] = 'bytes=0-1023'
    try:
        scode, _ = _raw_get(urljoin(url, seg[0]), h, timeout=10)
    except Exception as e:
        return '分片ERR %s' % e
    return 200 if scode in (200, 206) else '分片%s' % scode

def play(params):
    q = parse_qs(params or '')
    cid = (q.get('id') or ['24581'])[0]
    header = {'User-Agent': UA, 'Referer': REFERER}
    cands = []
    # 网页同款 exchange 签名线排第一（用户手机网页就在播这条）；
    # pulse 经 Java OkHttp 打，Python 指纹 567 不再挡路
    try:
        a, b = _pulse()
        try:
            u = _exchange(cid, a, b)
        except Exception:
            a, b = _pulse(force=True)
            u = _exchange(cid, a, b)
        if '.m3u8' in u and u not in cands:
            cands.append(u)
    except Exception:
        pass
    codes = []
    for u in cands:
        st = _probe(u, header)
        codes.append('%s=%s' % (u.split('/')[2], st))
        if st == 200:
            return {'url': u, 'header': header}
    # 签名线不通再试 App 三线
    try:
        for u in _app_streams(cid):
            if u in cands:
                continue
            st = _probe(u, header)
            codes.append('%s=%s' % (u.split('/')[2], st))
            if st == 200:
                return {'url': u, 'header': header}
    except Exception:
        pass
    if not codes:
        raise Exception('iqilu no stream id=%s' % cid)
    raise Exception('iqilu 各线自测全挂 id=%s %s' % (cid, ' '.join(codes)))

def channels():
    return [{'name': n, 'params': 'id=%s' % i} for n, i in CHANNELS]

class Spider(BaseSpider):
    def getName(self): return '山东广播电视台齐鲁网'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'live', 'type_name': '直播频道'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': c['params'], 'vod_name': c['name'], 'vod_pic': '', 'vod_remarks': ''}
                for c in channels()]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        name = next((c['name'] for c in channels() if c['params'] == ids[0]), ids[0])
        return {'list': [{'vod_id': ids[0], 'vod_name': name, 'vod_play_from': 'iqilu',
                          'vod_play_url': name + '$' + ids[0]}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': c['params'], 'vod_name': c['name']}
                         for c in channels() if key in c['name']]}
    def playerContent(self, flag, id, vipFlags):
        r = play(id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'], 'header': r['header']}
