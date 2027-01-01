# -*- coding: utf-8 -*-
# 湖北广播电视台 hbtv Py 源（龙直播 play/channels + 影视 class Spider 双接口）
# 机制（2026-12-31 实测）:
#   页面 news.hbtv.com.cn/app/tv/431 内嵌 liveList 签名 m3u8 直拉 403，
#   须先带页面 cookie 连 wss://remote-wa.cjyun.org.cn/liveweb 发一次心跳
#   (client_id/aa_look/client_token)，再调 /ajax/get_cdn_leech 换带
#   extrakey/aalook 的真流，列表分片才放行。心跳断开 35 秒后列表仍可拉。
#   电视 6 台全 1280x720：湖北卫视/经视/综合/影视/教育/垄上频道；
#   公共·新闻、湖北生活页面已注释且源 404，不进名单。广播不要。
#   经电信代理逐台列表含分片、抓段验 720P。大陆直连不用链。
# 名单行: 台名,py://hbtv.py?id=431
import sys, json, re, os, socket, ssl, base64, struct, time
from urllib.parse import parse_qs, urlparse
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
PAGE = 'https://news.hbtv.com.cn/app/tv/431'
CHANNELS = [
    ('湖北卫视', 431),
    ('湖北经视', 432),
    ('湖北综合', 433),
    ('湖北影视', 435),
    ('湖北教育', 437),
    ('垄上频道', 438),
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

def _session():
    if requests is None:
        raise Exception('hbtv needs requests')
    s = requests.Session()
    s.headers.update({'User-Agent': UA, 'Referer': PAGE})
    px = _proxies()
    if px:
        s.proxies.update(px)
    return s

def _parse_channels(html):
    # 去掉 // 注释行（公共·新闻/湖北生活已下线）
    lines = [l for l in html.splitlines() if not l.strip().startswith('//')]
    h = '\n'.join(lines)
    out = []
    for i, name, url in re.findall(
            r'id:\s*(\d+),[^}]*?name:\s*"([^"]+)"[^}]*?stream:\s*"(https://[^"]*new-hbtv[^"]+)"', h, re.S):
        out.append((name, int(i), url))
    return out

def _ws_connect(host, port, path):
    px = (_proxies() or {}).get('https')
    if px:
        u = urlparse(px)
        s = socket.create_connection((u.hostname, u.port), timeout=15)
        if u.scheme.startswith('socks'):
            s.sendall(b'\x05\x01\x00')
            if s.recv(2) != b'\x05\x00':
                raise Exception('hbtv socks auth fail')
            hb = host.encode()
            s.sendall(b'\x05\x01\x00\x03' + bytes([len(hb)]) + hb + struct.pack('>H', port))
            r = s.recv(10)
            if len(r) < 2 or r[1] != 0:
                raise Exception('hbtv socks connect fail')
        else:
            s.sendall(('CONNECT %s:%d HTTP/1.1\r\nHost: %s:%d\r\n\r\n' % (host, port, host, port)).encode())
            resp = b''
            while b'\r\n\r\n' not in resp:
                resp += s.recv(4096)
            if b' 200' not in resp.split(b'\r\n')[0]:
                raise Exception('hbtv proxy connect fail')
    else:
        s = socket.create_connection((host, port), timeout=15)
    ss = ssl.create_default_context().wrap_socket(s, server_hostname=host)
    key = base64.b64encode(os.urandom(16)).decode()
    ss.sendall(('GET %s HTTP/1.1\r\nHost: %s\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                'Sec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n'
                'Origin: https://news.hbtv.com.cn\r\nUser-Agent: %s\r\n\r\n'
                % (path, host, key, UA)).encode())
    resp = b''
    while b'\r\n\r\n' not in resp:
        resp += ss.recv(4096)
    if b'101' not in resp.split(b'\r\n')[0]:
        raise Exception('hbtv ws handshake fail: %s' % resp[:80])
    return ss

def _heartbeat(cookies):
    ss = _ws_connect('remote-wa.cjyun.org.cn', 443, '/liveweb')
    try:
        data = json.dumps({'client_id': cookies.get('client-id', ''),
                           'aa_look': cookies.get('aa-look', ''),
                           'client_token': cookies.get('client-token', '')}).encode()
        mask = os.urandom(4)
        hdr = bytearray([0x81])
        if len(data) < 126:
            hdr.append(0x80 | len(data))
        elif len(data) < 65536:
            hdr.append(0x80 | 126)
            hdr += struct.pack('>H', len(data))
        ss.sendall(bytes(hdr) + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))
        time.sleep(1.5)
    finally:
        try:
            ss.close()
        except Exception:
            pass

def _fetch():
    s = _session()
    r = s.get(PAGE, timeout=15)
    r.raise_for_status()
    chans = _parse_channels(r.text)
    if not chans:
        raise Exception('hbtv empty channel list')
    return s, chans

def play(params):
    q = parse_qs(params or '')
    cid = (q.get('id') or ['431'])[0]
    s, chans = _fetch()
    target = next((c for c in chans if str(c[1]) == str(cid)), None)
    if not target:
        raise Exception('hbtv channel not found: %s' % cid)
    _heartbeat(s.cookies.get_dict())
    cid_cookie = s.cookies.get_dict().get('client-id', '')
    r = s.get('https://news.hbtv.com.cn/ajax/get_cdn_leech',
              params={'url': target[2], 'client-id': cid_cookie},
              headers={'X-Requested-With': 'XMLHttpRequest'}, timeout=15)
    r.raise_for_status()
    d = r.json()
    if not d.get('data'):
        raise Exception('hbtv leech fail: %s' % str(d)[:200])
    return {'url': d['data'], 'header': {'User-Agent': UA, 'Referer': PAGE}}

def channels():
    try:
        _, chans = _fetch()
        return [{'name': n, 'params': 'id=%s' % i} for n, i, u in chans]
    except Exception:
        return [{'name': n, 'params': 'id=%s' % i} for n, i in CHANNELS]

class Spider(BaseSpider):
    def getName(self): return '湖北广播电视台'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'live', 'type_name': '直播频道'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': c['params'], 'vod_name': c['name'], 'vod_pic': '', 'vod_remarks': ''}
                for c in channels()]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        name = next((c['name'] for c in channels() if c['params'] == ids[0]), ids[0])
        return {'list': [{'vod_id': ids[0], 'vod_name': name, 'vod_play_from': 'hbtv',
                          'vod_play_url': name + '$' + ids[0]}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': c['params'], 'vod_name': c['name']}
                         for c in channels() if key in c['name']]}
    def playerContent(self, flag, id, vipFlags):
        r = play(id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'], 'header': r['header']}
