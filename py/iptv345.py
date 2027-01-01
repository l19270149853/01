# coding=utf-8
# iptv345.com 网络电视直播 (api: iptv345)
# 结构: ?tid=tv/ty/ys/ws/gt 分类列表, ?act=play&tid=&id= 播放页
# 播放页 <select id="playURL"> 里线路是混淆串 (每台线数不一, 2-10 条), 页面 JS 解码:
#   反转 -> base64 -> 与(key+固定后缀)逐字异或 -> base64
#   再把 token=旧值 换成 token=新值, 删掉 key 本身
# 解出 https://p.iptv200.com/play.php?token=..&tid=..&id=..&p=N&type=.flv
# 302 跳真实流: 线路1-6 FLV, 线路7-8 m3u8 (带 sign, 现取现用)
# 2026-12-30 实测: NOW新闻台 线路1 FLV 200 出流, 线路7 m3u8 200 含分片
# key/token/后缀都从页面现解析, 站方轮换变量名也能跟
import sys
sys.path.append('..')
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider:
        def __init__(self):
            pass

import re
import base64

HOST = "https://iptv345.com"
UA = ("Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 "
      "Chrome/120 Mobile Safari/537.36")
CATS = [("tv", "综合"), ("ty", "体育"), ("ys", "央视"),
        ("ws", "卫视"), ("gt", "港澳台")]


def _eval_concat(expr):
    # 求值 "a"+"b".split("").reverse().join("") 这种拼接表达式
    out = []
    for m in re.finditer(r'"([^"]*)"(\.split\(""\)\.reverse\(\)\.join\(""\))?', expr):
        s = m.group(1)
        if m.group(2):
            s = s[::-1]
        out.append(s)
    return "".join(out)


def _decode_page(html):
    # 返回该台全部线路真实播放地址列表 (线数以页面 option 为准)
    # 找变量脚本: var A=""; var B=拼接; var C=""; var D=拼接; A=B; E="hex"; C=D;
    m = re.search(
        r'var\s+(\w+)\s*=\s*"";\s*var\s+\w+\s*=\s*([^;]+);'
        r'\s*var\s+(\w+)\s*=\s*"";\s*var\s+\w+\s*=\s*([^;]+);'
        r'\s*\1\s*=\s*\w+;\s*\w+\s*=\s*"([0-9a-f]+)";\s*\3\s*=\s*\w+;',
        html)
    if not m:
        return []
    key = _eval_concat(m.group(2))       # nuczt
    token_new = _eval_concat(m.group(4))  # iseen
    token_old = m.group(5)                # zrfaa
    # 异或后缀: key = key+"xxxx"
    sm = re.search(r'key\s*=\s*key\s*\+\s*"([^"]+)"', html)
    suffix = sm.group(1) if sm else ""
    xor_key = key + suffix

    def decode(enc):
        raw = base64.b64decode(enc[::-1]).decode('latin1')
        code = "".join(chr(ord(c) ^ ord(xor_key[i % len(xor_key)]))
                       for i, c in enumerate(raw))
        url = base64.b64decode(code).decode('latin1')
        url = url.replace("token=" + token_old, "token=" + token_new)
        url = url.replace(key, "")
        return url

    opts = re.findall(r'<option[^>]*value="([^"]+)"[^>]*>([^<]*)', html)
    lines = []
    for val, name in opts:
        try:
            lines.append((name.strip(), decode(val)))
        except Exception:
            pass
    # m3u8 线路排前面 (EXO 能播), FLV 在后
    lines.sort(key=lambda x: 0 if '.flv' not in x[1] else 1)
    return lines


class Spider(BaseSpider):
    def getName(self):
        return "iptv345"

    def init(self, extend=""):
        pass

    def _get(self, url):
        try:
            r = self.fetch(url, headers={"User-Agent": UA,
                                         "Referer": HOST + "/"})
            return r.text
        except Exception:
            import urllib.request
            req = urllib.request.Request(
                url, headers={"User-Agent": UA, "Referer": HOST + "/"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                return resp.read().decode('utf-8', 'replace')

    def homeContent(self, filter):
        return {"class": [{"type_id": tid, "type_name": name}
                          for tid, name in CATS]}

    def homeVideoContent(self):
        return {"list": []}

    def categoryContent(self, tid, pg, filter, extend):
        html = self._get("%s/?tid=%s" % (HOST, tid))
        vids = []
        seen = set()
        for href, name in re.findall(
                r'href="(\?act=play&tid=[^"]+)"[^>]*>(.*?)</a>', html, re.S):
            name = re.sub(r'<[^>]+>', '', name).strip()
            if not name or href in seen:
                continue
            seen.add(href)
            vids.append({"vod_id": href, "vod_name": name,
                         "vod_pic": "", "vod_remarks": ""})
        return {"list": vids, "page": 1, "pagecount": 1,
                "limit": len(vids), "total": len(vids)}

    def detailContent(self, ids):
        href = ids[0]
        html = self._get(HOST + "/" + href)
        tm = re.search(r'<title>([^<]+)</title>', html)
        name = tm.group(1).split(' - ')[0].strip() if tm else href
        lines = _decode_page(html)
        play_url = "#".join("%s$%s" % (n, u) for n, u in lines)
        return {"list": [{
            "vod_id": href,
            "vod_name": name,
            "vod_pic": "",
            "vod_play_from": "iptv345",
            "vod_play_url": play_url,
        }]}

    def searchContent(self, key, quick, pg="1"):
        result = []
        for tid, _ in CATS:
            for v in self.categoryContent(tid, 1, False, {})["list"]:
                if key in v["vod_name"]:
                    result.append(v)
        return {"list": result}

    def playerContent(self, flag, id, vipFlags):
        return {"parse": 0, "playUrl": "", "url": id,
                "header": {"User-Agent": UA, "Referer": HOST + "/"}}

    def localProxy(self, param):
        return None

    def destroy(self):
        pass


# ---- 龙直播 play/channels 接口 ----
import os
try:
    import requests as _requests
except Exception:
    _requests = None


def _proxies():
    for k in ("https_proxy", "HTTPS_PROXY", "http_proxy", "HTTP_PROXY", "all_proxy", "ALL_PROXY"):
        v = os.environ.get(k)
        if v:
            return {"http": v, "https": v}
    return None


def _get_page(url):
    h = {"User-Agent": UA, "Referer": HOST + "/"}
    if _requests:
        r = _requests.get(url, headers=h, proxies=_proxies(), timeout=15)
        r.raise_for_status()
        return r.text
    import urllib.request
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode('utf-8', 'replace')


def _cat_channels(tid):
    html = _get_page("%s/?tid=%s" % (HOST, tid))
    out, seen = [], set()
    for href, name in re.findall(r'href="(\?act=play&tid=[^"]+)"[^>]*>(.*?)</a>', html, re.S):
        name = re.sub(r'<[^>]+>', '', name).strip()
        m = re.search(r'id=(\d+)', href)
        if not name or not m or href in seen:
            continue
        seen.add(href)
        out.append({"name": name, "params": {"tid": tid, "id": m.group(1)}})
    return out


def _norm_params(params):
    # 龙直播传的是字符串 "tid=gt&id=17&p=1", 也兼容 dict / JSON 串
    if not params:
        return {}
    if isinstance(params, dict):
        return params
    s = str(params).strip()
    if s.startswith("{"):
        try:
            import json
            d = json.loads(s)
            if isinstance(d, dict):
                return d
        except Exception:
            pass
    from urllib.parse import parse_qs
    return {k: v[0] for k, v in parse_qs(s.lstrip("?")).items() if v}


def channels(params=None):
    tid = _norm_params(params).get("tid", "gt")
    return _cat_channels(tid)


def play(params):
    params = _norm_params(params)
    tid = params.get("tid", "gt")
    cid = params.get("id", "")
    p = int(params.get("p", 1) or 1)
    html = _get_page("%s/?act=play&tid=%s&id=%s" % (HOST, tid, cid))
    lines = _decode_page(html)
    if not lines:
        raise Exception("iptv345 取流失败 tid=%s id=%s 无线路" % (tid, cid))
    if p < 1 or p > len(lines):
        raise Exception("iptv345 线路不存在 tid=%s id=%s p=%d 该台只有%d线"
                        % (tid, cid, p, len(lines)))
    return {"url": lines[p - 1][1],
            "header": {"User-Agent": UA, "Referer": HOST + "/"}}
