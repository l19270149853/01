# coding=utf-8
# 四季線上 4GTV (api: 4gtv)
# 机制: api2.4gtv.tv/Channel/GetChannelBySetID/4 频道列表(87台)
#       POST /Channel/GetChannelUrl3 value=AES-256-CBC(JSON) -> 解密 Data -> flstURLs
# 龙直播名单行: 频道名,plive://链|MPV硬解?u=py://4gtv.py?id=118&asset=4gtv-4gtv045
# 影视站点条目: {"key":"4gtv","name":"4GTV","type":3,"api":"4gtv.py","searchable":1,"quickSearch":1,"filterable":0}
import sys
sys.path.append('..')
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider:
        def __init__(self):
            pass

import os
import re
import json
import base64
import uuid
import hashlib
from datetime import datetime, timedelta

try:
    from urllib.parse import parse_qs, quote_plus
except Exception:
    from urlparse import parse_qs
    from urllib import quote_plus

API = "https://api2.4gtv.tv"
UA = ("Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 "
      "Chrome/120 Mobile Safari/537.36")
_KEY = b"ilyB29ZdruuQjC45JhBBR7o2Z8WJ26Vg"
_IV = b"JUMxvVMmszqUTeKn"

# ---------------- 纯 Python AES-256-CBC (Chaquopy 不一定带 Crypto) ----------------
def _gf_mul(a, b):
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        hi = a & 0x80
        a = (a << 1) & 0xFF
        if hi:
            a ^= 0x1B
        b >>= 1
    return p

def _gf_pow(a, e):
    r = 1
    while e:
        if e & 1:
            r = _gf_mul(r, a)
        a = _gf_mul(a, a)
        e >>= 1
    return r

_SBOX = []
for _i in range(256):
    _inv = 0 if _i == 0 else _gf_pow(_i, 254)
    _s = _inv
    for _r in (1, 2, 3, 4):
        _s ^= ((_inv << _r) | (_inv >> (8 - _r))) & 0xFF
    _SBOX.append((_s ^ 0x63) & 0xFF)
_INV_SBOX = [0] * 256
for _i, _v in enumerate(_SBOX):
    _INV_SBOX[_v] = _i
_RCON = [1, 2, 4, 8, 16, 32, 64, 128, 27, 54, 108, 216, 171, 77]

def _expand_key(key):
    nk = len(key) // 4
    nr = nk + 6
    w = [list(key[4 * i:4 * i + 4]) for i in range(nk)]
    for i in range(nk, 4 * (nr + 1)):
        t = list(w[i - 1])
        if i % nk == 0:
            t = [_SBOX[t[1]] ^ _RCON[i // nk - 1], _SBOX[t[2]],
                 _SBOX[t[3]], _SBOX[t[0]]]
        elif nk > 6 and i % nk == 4:
            t = [_SBOX[x] for x in t]
        w.append([w[i - nk][j] ^ t[j] for j in range(4)])
    return w, nr

def _add_rk(s, w, rnd):
    for c in range(4):
        for r in range(4):
            s[c][r] ^= w[rnd * 4 + c][r]

def _shift(s, inv=False):
    for r in range(1, 4):
        row = [s[c][r] for c in range(4)]
        k = (4 - r) if inv else r
        row = row[k:] + row[:k]
        for c in range(4):
            s[c][r] = row[c]

def _mix(s, inv=False):
    for c in range(4):
        a = s[c]
        if not inv:
            s[c] = [_gf_mul(a[0], 2) ^ _gf_mul(a[1], 3) ^ a[2] ^ a[3],
                    a[0] ^ _gf_mul(a[1], 2) ^ _gf_mul(a[2], 3) ^ a[3],
                    a[0] ^ a[1] ^ _gf_mul(a[2], 2) ^ _gf_mul(a[3], 3),
                    _gf_mul(a[0], 3) ^ a[1] ^ a[2] ^ _gf_mul(a[3], 2)]
        else:
            s[c] = [_gf_mul(a[0], 14) ^ _gf_mul(a[1], 11) ^ _gf_mul(a[2], 13) ^ _gf_mul(a[3], 9),
                    _gf_mul(a[0], 9) ^ _gf_mul(a[1], 14) ^ _gf_mul(a[2], 11) ^ _gf_mul(a[3], 13),
                    _gf_mul(a[0], 13) ^ _gf_mul(a[1], 9) ^ _gf_mul(a[2], 14) ^ _gf_mul(a[3], 11),
                    _gf_mul(a[0], 11) ^ _gf_mul(a[1], 13) ^ _gf_mul(a[2], 9) ^ _gf_mul(a[3], 14)]

def _aes_block(block, w, nr, decrypt=False):
    s = [[block[c * 4 + r] for r in range(4)] for c in range(4)]
    if not decrypt:
        _add_rk(s, w, 0)
        for rnd in range(1, nr):
            s = [[_SBOX[s[c][r]] for r in range(4)] for c in range(4)]
            _shift(s)
            _mix(s)
            _add_rk(s, w, rnd)
        s = [[_SBOX[s[c][r]] for r in range(4)] for c in range(4)]
        _shift(s)
        _add_rk(s, w, nr)
    else:
        _add_rk(s, w, nr)
        for rnd in range(nr - 1, 0, -1):
            s = [[_INV_SBOX[s[c][r]] for r in range(4)] for c in range(4)]
            _shift(s, inv=True)
            _add_rk(s, w, rnd)
            _mix(s, inv=True)
        s = [[_INV_SBOX[s[c][r]] for r in range(4)] for c in range(4)]
        _shift(s, inv=True)
        _add_rk(s, w, 0)
    return bytes(s[c][r] for c in range(4) for r in range(4))

def _aes_cbc(data, decrypt=False):
    w, nr = _expand_key(_KEY)
    if not decrypt:
        pad = 16 - len(data) % 16
        data = data + bytes([pad]) * pad
    out = b""
    prev = _IV
    for i in range(0, len(data), 16):
        blk = data[i:i + 16]
        if not decrypt:
            x = bytes(blk[j] ^ prev[j] for j in range(16))
            prev = _aes_block(x, w, nr)
            out += prev
        else:
            x = _aes_block(blk, w, nr, decrypt=True)
            out += bytes(x[j] ^ prev[j] for j in range(16))
            prev = blk
    if decrypt and out:
        out = out[:-out[-1]]
    return out

# ---------------- 网络: 经链代理 (龙直播传本机口环境变量 / 影视 site_proxy 标记) ----------------
def _proxies():
    for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY"):
        v = os.environ.get(k)
        if v:
            return {"http": v, "https": v}
    for p in ("files/site_proxy.txt", "/data/user/0/com.github.tvbox.osc/files/site_proxy.txt"):
        try:
            with open(p) as f:
                v = f.read().strip()
            if v:
                return {"http": v, "https": v}
        except Exception:
            pass
    return None

_SESSION = [None]

def _req(url, data=None, extra_headers=None, json_body=False):
    headers = {"User-Agent": UA, "Referer": "https://m.4gtv.tv/",
               "Origin": "https://m.4gtv.tv", "Accept": "application/json, text/plain, */*",
               "Accept-Language": "zh-TW,zh;q=0.9",
               "sec-ch-ua": '"Chromium";v="120", "Google Chrome";v="120"',
               "sec-ch-ua-mobile": "?1", "sec-ch-ua-platform": '"Android"',
               "Sec-Fetch-Dest": "empty", "Sec-Fetch-Mode": "cors",
               "Sec-Fetch-Site": "same-site"}
    if data is not None:
        headers["Content-Type"] = ("application/json" if json_body
                                   else "application/x-www-form-urlencoded")
    if extra_headers:
        headers.update(extra_headers)
    try:
        import requests
        if _SESSION[0] is None:
            _SESSION[0] = requests.Session()
            # 预热拿 cookie (AWSALB/__cf_bm), 同会话再取流
            try:
                _SESSION[0].get(API + "/Channel/GetChannelBySetID/4",
                                headers={"User-Agent": UA}, timeout=15,
                                verify=False, proxies=_proxies())
            except Exception:
                pass
        r = _SESSION[0].request("POST" if data is not None else "GET", url,
                             data=data, headers=headers, timeout=20,
                             verify=False, proxies=_proxies())
        if r.status_code != 200:
            raise Exception("status %s %s" % (r.status_code, r.text[:120]))
        return r.text
    except ImportError:
        pass
    import ssl
    try:
        import urllib.request as ur
    except Exception:
        import urllib2 as ur
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = ur.Request(url, data=data.encode() if isinstance(data, str) else data,
                     headers=headers)
    with ur.urlopen(req, timeout=20, context=ctx) as resp:
        return resp.read().decode("utf-8", "replace")

def _channel_list():
    txt = _req(API + "/Channel/GetChannelBySetID/4")
    return json.loads(txt).get("Data") or []


_HEAD_KEY = "PyPJU25iI2IQCMWq7kblwh9sGCypqsxMp4sKjJo95SK43h08ff+j1nbWliTySSB+N67BnXrYv9DfwK+ue5wWkg=="

def _auth():
    dec = _aes_cbc(base64.b64decode(_HEAD_KEY), decrypt=True).decode("utf-8")
    date = (datetime.utcnow() + timedelta(hours=8)).strftime("%Y%m%d")
    return base64.b64encode(
        hashlib.sha512((date + dec).encode("utf-8")).digest()).decode()

def _play_url_app(fn_id, asset):
    # 新版 App 接口: POST /App/GetChannelUrl2 JSON + 4GTV_AUTH 每日头
    enc_key = str(uuid.uuid4()).upper()
    payload = {"fnCHANNEL_ID": int(fn_id), "fsDEVICE_TYPE": "mobile",
               "clsAPP_IDENTITY_VALIDATE_ARUS": {"fsVALUE": "",
                                                  "fsENC_KEY": enc_key},
               "fsASSET_ID": asset}
    headers = {"4GTV_AUTH": _auth(), "fsDEVICE": "iOS", "fsVALUE": "",
               "fsVERSION": "3.2.1", "fsENC_KEY": enc_key,
               "User-Agent": "%E5%9B%9B%E5%AD%A3%E7%B7%9A%E4%B8%8A/1 "
                             "CFNetwork/1568.200.51 Darwin/24.1.0"}
    txt = _req(API + "/App/GetChannelUrl2", data=json.dumps(payload),
               extra_headers=headers, json_body=True)
    data = json.loads(txt).get("Data") or {}
    urls = data.get("flstURLs") or []
    if not urls:
        raise Exception("App no flstURLs: %s" % txt[:200])
    for u in urls:
        if "cds.cdn.hinet.net" not in u:
            return u
    return urls[0]

def _play_url_old(fn_id, asset):
    j = {"fnCHANNEL_ID": int(fn_id), "fsASSET_ID": asset,
         "fsDEVICE_TYPE": "mobile",
         "clsIDENTITY_VALIDATE_ARUS": {"fsVALUE": ""}}
    enc = base64.b64encode(_aes_cbc(json.dumps(j).encode("utf-8"))).decode()
    txt = _req(API + "/Channel/GetChannelUrl3",
               data="value=" + quote_plus(enc))
    data = json.loads(txt).get("Data")
    if not data:
        raise Exception("GetChannelUrl3 no data: %s" % txt[:200])
    dec = _aes_cbc(base64.b64decode(data), decrypt=True).decode("utf-8", "replace")
    urls = json.loads(dec).get("flstURLs") or []
    if not urls:
        raise Exception("no flstURLs: %s" % dec[:200])
    return urls[0]


# 歐菲中繼源（用戶以前能看的那套，live.yiwo.uk，pid=asset）
YIWO = {'4gtv-4gtv009': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv009&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv040': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv040&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv041': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv041&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv052': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv052&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv074': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv074&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv076': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv076&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv084': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv084&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv085': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv085&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv102': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv102&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv103': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv103&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv104': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv104&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv156': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv156&sd=1080&proxy=false&token=yiwo', '4gtv-4gtv158': 'http://live.yiwo.uk:50002/index.m3u8?pid=4gtv-4gtv158&sd=1080&proxy=false&token=yiwo', 'daystar': 'http://live.yiwo.uk:50002/index.m3u8?pid=daystar&sd=1080&proxy=false&token=yiwo', 'iNEWS': 'http://live.yiwo.uk:50002/index.m3u8?pid=iNEWS&sd=1080&proxy=false&token=yiwo', 'litv-ftv16': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-ftv16&sd=1080&proxy=false&token=yiwo', 'litv-ftv17': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-ftv17&sd=1080&proxy=false&token=yiwo', 'litv-longturn14': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-longturn14&sd=1080&proxy=false&token=yiwo', 'litv-xinchuang01': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-xinchuang01&sd=1080&proxy=false&token=yiwo', 'litv-xinchuang02': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-xinchuang02&sd=1080&proxy=false&token=yiwo', 'litv-xinchuang03': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-xinchuang03&sd=1080&proxy=false&token=yiwo', 'litv-xinchuang11': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-xinchuang11&sd=1080&proxy=false&token=yiwo', 'litv-xinchuang12': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-xinchuang12&sd=1080&proxy=false&token=yiwo', 'litv-xinchuang18': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-xinchuang18&sd=1080&proxy=false&token=yiwo', 'litv-xinchuang19': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-xinchuang19&sd=1080&proxy=false&token=yiwo', 'litv-xinchuang20': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-xinchuang20&sd=1080&proxy=false&token=yiwo', 'litv-xinchuang21': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-xinchuang21&sd=1080&proxy=false&token=yiwo', 'litv-xinchuang22': 'http://live.yiwo.uk:50002/index.m3u8?pid=litv-xinchuang22&sd=1080&proxy=false&token=yiwo', 'nnews-zh': 'http://live.yiwo.uk:50002/index.m3u8?pid=nnews-zh&sd=1080&proxy=false&token=yiwo'}

_WARMED = set()
def _warm(asset):
    # 先经链打开频道页拿 cookie/WAF 放行, 再调 api2 (手机网页能播、py 直调 api2 回403)
    if asset in _WARMED:
        return
    _WARMED.add(asset)
    try:
        import requests
        if _SESSION[0] is None:
            _SESSION[0] = requests.Session()
        _SESSION[0].get("https://m.4gtv.tv/channel/%s?set=4" % asset,
                        headers={"User-Agent": UA,
                                 "Accept-Language": "zh-TW,zh;q=0.9"},
                        timeout=15, verify=False, proxies=_proxies())
    except Exception:
        pass

def _play_url_ofiii(asset):
    # ofiii 同源接口 (2026-12-31 实测通): asset 即 cdnCode, 无登录无签名,
    # 只取 asset_urls 正片 master, 广告 ad_urls 永不调
    url = ("https://cdi.ofiii.com/ofiii_cdi/video/urls?device_type=msite"
           "&device_id=%s&media_type=channel&asset_id=%s&project_num=OFWEB01"
           % (uuid.uuid4(), quote_plus(asset)))
    headers = {"User-Agent": UA, "Referer": "https://www.ofiii.com/",
               "Accept": "application/json, text/plain, */*"}
    import requests
    r = requests.get(url, headers=headers, timeout=15, verify=False,
                     proxies=_proxies())
    if r.status_code != 200:
        raise Exception("ofiii status %s %s" % (r.status_code, r.text[:120]))
    urls = [u for u in (r.json().get("asset_urls") or [])
            if "/ocean/video/playlist/" in u
            and u.split("?")[0].endswith("/master.m3u8")]
    if not urls:
        raise Exception("ofiii no main stream: %s" % r.text[:200])
    return urls[0]

def _play_url(fn_id, asset):
    # api2 被 WAF 403 (预热/指纹都无效, 手机日志实锤), 先走 ofiii 同源接口
    try:
        return _play_url_ofiii(asset)
    except Exception as e0:
        pass
    _warm(asset)
    try:
        return _play_url_app(fn_id, asset)
    except Exception as e1:
        try:
            return _play_url_old(fn_id, asset)
        except Exception as e2:
            if asset in YIWO:
                return YIWO[asset]
            raise Exception("ofiii: %s | App接口: %s | 旧接口: %s"
                            % (e0, e1, e2))

# 内嵌频道表(87台): 列表接口403/失败时兜底, 影视不空白
_CATS = [['綜合', [['民視第一台', 1, '4gtv-4gtv003'], ['民視台灣台', 2, '4gtv-4gtv001'], ['民視', 3, '4gtv-4gtv002'], ['大愛電視', 209, '4gtv-live007'], ['中視', 4, '4gtv-4gtv040'], ['華視', 6, '4gtv-4gtv041'], ['三立綜合台', 169, '4gtv-live207'], ['客家電視台', 107, '4gtv-4gtv043'], ['TVBS精采台', 227, '4gtv-4gtv067'], ['靖天綜合台', 21, '4gtv-4gtv046'], ['新唐人亞太台', 223, '4gtv-live050'], ['ARIRANG阿里郎頻道', 189, '4gtv-4gtv079'], ['原住民族電視台', 124, '4gtv-4gtv080'], ['東森購物二台', 499, '4gtv-live049'], ['東森購物一台', 173, '4gtv-live047'], ['東森購物四台', 500, '4gtv-live046'], ['Nice TV 靖天歡樂台', 119, '4gtv-4gtv054'], ['韓國娛樂台 KMTV', 446, '4gtv-4gtv016'], ['東森購物三台', 287, '4gtv-live048'], ['INULTRA', 501, '4gtv-4gtv070'], ['OUTtv', 502, '4gtv-live140'], ['好消息2台', 8, 'litv-ftv17'], ['人間衛視', 210, '4gtv-live008']]], ['音樂綜藝', [['靖天日本台', 22, '4gtv-4gtv047'], ['民視綜藝台', 16, '4gtv-4gtv004'], ['豬哥亮歌廳秀', 113, '4gtv-4gtv006'], ['靖天育樂台', 83, '4gtv-4gtv062'], ['KLT-靖天國際台', 84, '4gtv-4gtv063'], ['靖天資訊台', 88, '4gtv-4gtv065'], ['TVBS歡樂台', 184, '4gtv-4gtv068'], ['灣聲線上音樂廳', 285, '4gtv-live088']]], ['兒童與青少年', [['LiveABC互動英語頻道', 188, '4gtv-live030'], ['ELTV生活英語台', 490, 'litv-xinchuang20'], ['靖天卡通台', 15, '4gtv-4gtv044'], ['靖洋卡通Nice Bingo', 59, '4gtv-4gtv057'], ['MOMO親子台', 231, '4gtv-live107'], ['經典卡通台', 202, '4gtv-live022'], ['精選動漫台', 204, '4gtv-live024']]], ['新聞財經', [['鏡電視新聞台', 268, '4gtv-4gtv075'], ['東森新聞台', 292, '4gtv-4gtv152'], ['華視新聞', 34, '4gtv-4gtv052'], ['民視新聞台', 31, 'litv-ftv13'], ['三立新聞iNEWS', 229, '4gtv-live089'], ['TVBS新聞', 473, 'media-live072'], ['東森財經新聞台', 293, '4gtv-4gtv153'], ['中視新聞', 33, '4gtv-4gtv074'], ['寰宇新聞台', 36, 'litv-longturn14'], ['寰宇新聞台灣台', 280, '4gtv-4gtv156'], ['SBN全球財經台', 224, '4gtv-live060'], ['寰宇財經台', 281, '4gtv-4gtv158'], ['TVBS', 472, 'media-live073'], ['ABC Australia 澳洲公廣頻道', 498, '4gtv-live167'], ['NHK WORLD-JAPAN', 461, '4gtv-live168'], ['FRANCE24 英文台', 316, '4gtv-live146'], ['半島國際新聞台', 462, '4gtv-live157']]], ['運動', [['getwin sport運動台', 93, '4gtv-4gtv035'], ['博斯高球台', 486, 'litv-xinchuang05'], ['博斯高球二台', 494, 'litv-xinchuang06'], ['博斯運動一台', 487, 'litv-xinchuang07'], ['博斯無限台', 489, 'litv-xinchuang10'], ['博斯網球台', 488, 'litv-xinchuang09'], ['博斯運動二台', 495, 'litv-xinchuang08'], ['博斯魅力台', 493, 'litv-xinchuang04'], ['博斯無限二台', 496, 'litv-xinchuang13'], ['智林體育台', 58, '4gtv-4gtv101'], ['時尚運動X', 69, '4gtv-4gtv014'], ['車迷TV', 160, '4gtv-live201']]], ['生活旅遊時尚', [['民視旅遊台', 61, 'litv-ftv07'], ['滾動力rollor', 249, '4gtv-live012'], ['亞洲旅遊台', 250, '4gtv-4gtv076'], ['愛爾達生活旅遊台', 237, '4gtv-live120'], ['LUXE TV Channel', 175, '4gtv-live121'], ['TV5MONDE STYLE HD 生活時尚', 178, '4gtv-live122'], ['MagellanTV頻道 (麥哲倫頻道) ', 450, '4gtv-live123']]], ['戲劇、電影與紀錄片', [['ROCK Xstream搖滾極限頻道', 485, '4gtv-live124'], ['公視戲劇', 7, '4gtv-4gtv042'], ['民視影劇台', 24, 'litv-ftv09'], ['靖天戲劇台', 116, '4gtv-4gtv058'], ['靖洋戲劇台', 118, '4gtv-4gtv045'], ['金光布袋戲', 236, '4gtv-live144'], ['靖天映畫', 42, '4gtv-4gtv055'], ['靖天電影台', 82, '4gtv-4gtv061'], ['wedotv Movies', 503, '4gtv-live148'], ['My Cinema Europe HD 我的歐洲電影', 463, 'litv-ftv10'], ['經典電影台', 201, '4gtv-live021']]], ['國會頻道', [['國會頻道1', 170, '4gtv-4gtv084'], ['國會頻道2', 171, '4gtv-4gtv085']]]]

# ---------------- 龙直播 py 源接口 ----------------
def play(params):
    # params: id=118&asset=4gtv-4gtv045
    q = parse_qs(params or "")
    fn_id = (q.get("id") or [""])[0]
    asset = (q.get("asset") or [""])[0]
    if not fn_id or not asset:
        raise Exception("params need id & asset")
    return {"url": _play_url(fn_id, asset),
            "header": {"User-Agent": UA, "Referer": "https://www.4gtv.tv/"}}

def channels():
    try:
        out = []
        for c in _channel_list():
            out.append({"name": c.get("fsNAME", ""),
                        "params": "id=%s&asset=%s" % (c.get("fnID"), c.get("fs4GTV_ID"))})
        if out:
            return out
    except Exception:
        pass
    return [{"name": n, "params": "id=%s&asset=%s" % (i, a)}
            for _g, vods in _CATS for n, i, a in vods]

# ---------------- 影视 class Spider 接口 ----------------
class Spider(BaseSpider):
    def getName(self):
        return "4gtv"

    def init(self, extend=""):
        pass

    def homeContent(self, filter):
        return {"class": [{"type_id": str(i), "type_name": g}
                          for i, (g, _v) in enumerate(_CATS)]}

    def categoryContent(self, tid, pg, filter, extend):
        try:
            idx = int(tid)
        except Exception:
            idx = 0
        if idx < 0 or idx >= len(_CATS):
            idx = 0
        g, chans = _CATS[idx]
        vods = [{"vod_id": "%s|%s|%s" % (i, a, n), "vod_name": n,
                 "vod_pic": "", "vod_remarks": g} for n, i, a in chans]
        return {"page": 1, "pagecount": 1, "limit": len(vods),
                "total": len(vods), "list": vods}

    def detailContent(self, ids):
        vid = ids[0]
        parts = vid.split("|")
        name = parts[2] if len(parts) > 2 else vid
        return {"list": [{"vod_id": vid, "vod_name": name,
                          "vod_play_from": "网页嗅探$$$4GTV",
                          "vod_play_url": "直播$" + vid + "$$$直播$" + vid}]}

    def playerContent(self, flag, id, vipFlags):
        parts = id.split("|")
        fn_id, asset = parts[0], parts[1]
        if flag == "网页嗅探":
            # 官方API/中继都被挡时走网页: 影视 WebView 打开频道页嗅探 m3u8
            # (手机浏览器挂VPN能播同理, 影视里需外挂VPN或站点proxy)
            return {"parse": 1, "playUrl": "",
                    "url": "https://m.4gtv.tv/channel/%s?set=4&ch=%s" % (asset, fn_id),
                    "header": {"User-Agent": UA}}
        return {"parse": 0, "playUrl": "", "url": _play_url(fn_id, asset),
                "header": {"User-Agent": UA, "Referer": "https://www.4gtv.tv/"}}

    def manualVideoCheck(self):
        return True

    def isVideoFormat(self, url):
        # 网页嗅探只认直播流: 官方直播 m3u8 形态为
        # {asset}-avc1_码率-mp4a_码率.m3u8?token=..&expires=..
        # 30 秒 logo 宣传片无 asset/avc1/token 特征, 精确排除
        u = (url or "").lower()
        if ".m3u8" not in u:
            return False
        # 只排除宣传片/广告特征, 其余 m3u8 全认(精确规则太严会挡直播)
        if re.search(r"(promo|/ad[s]?/|advert|logo|bumper|intro|"
                     r"pre[-_]?roll|commercial)", u):
            return False
        return True

    def searchContent(self, key, quick, pg="1"):
        vods = []
        for g, chans in _CATS:
            for n, i, a in chans:
                if key in n:
                    vods.append({"vod_id": "%s|%s|%s" % (i, a, n),
                                 "vod_name": n, "vod_pic": "",
                                 "vod_remarks": g})
        return {"list": vods}
