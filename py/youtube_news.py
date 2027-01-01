# -*- coding: utf-8 -*-
# 油管新闻直播 Py 源（TVBox / 影视类 App Spider 格式）
# 本 App 的 py 走 requests 直连，站点 proxy 键经 App 的标记文件传给 requests
# 需要油管站条目带 "proxy" 键（如 "proxy": "https://124.156.175.6:443"）
import os, re, sys, json
from urllib.parse import quote

import requests

sys.path.append('..')
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider:
        def __init__(self):
            pass


class Spider(BaseSpider):
    UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
          '(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36')
    headers = {
        'User-Agent': UA,
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Cookie': 'CONSENT=YES+1; SOCS=CAI',
    }

    # 分类 = 频道。想加频道就照格式往下加：('显示名', '@频道handle')
    CHANNELS = [
        ('TVBS新闻', '@TVBSNEWS01'),
        ('东森新闻', '@newsebc'),
        ('中天新闻', '@中天新聞CtiNews'),
        ('民视新闻', '@FTV_News'),
        ('华视新闻', '@CtsTw'),
        ('台视新闻', '@TTV_NEWS'),
        ('三立新闻', '@setnews-ch54'),
        ('镜新闻', '@mnews-tw'),
        ('中视新闻', '@twctvnews'),
        ('寰宇新闻', '@globalnewstw'),
        ('CGTN', '@CGTN'),
        ('NHK World', '@NHKWORLDJAPAN'),
        ('半岛英语', '@aljazeeraenglish'),
        ('Sky News', '@SkyNews'),
        ('DW News', '@dwnews'),
        ('ABC News', '@ABCNews'),
        ('CNA亚洲新闻台', '@channelnewsasia'),
        ('凤凰卫视', '@phoenixtvglobal'),
        ('澳广视', '@TDM_MACAU'),
        ('东森综合2台', '@ettv32'),
        ('新唐人亚太', '@NTDAPTV'),
        ('关键时刻', '@ebcCTime'),
        ('公视新闻', '@PNNPTS'),
    ]

    def init(self, extend=''):
        pass

    def getName(self):
        return '油管新闻直播'

    # ---------------- 站点代理 ----------------
    # App 进站时把本站 proxy 链的本地入口写在标记文件里，读到就给 requests 挂上。
    def _site_proxies(self):
        for k in ('http_proxy', 'https_proxy', 'HTTP_PROXY', 'HTTPS_PROXY'):
            v = os.environ.get(k)
            if v:
                return {'http': v, 'https': v}
        for p in ('/data/data/com.fongmi.android.tv/files/site_proxy.txt',
                  '/data/user/0/com.fongmi.android.tv/files/site_proxy.txt',
                  '/storage/emulated/0/Android/data/com.fongmi.android.tv/files/site_proxy.txt'):
            try:
                with open(p, 'r') as f:
                    u = f.read().strip()
                if u:
                    return {'http': u, 'https': u}
            except Exception:
                pass
        return None

    def _req(self, method, url, **kw):
        px = self._site_proxies()
        if px:
            try:
                return requests.request(method, url, proxies=px, **kw)
            except requests.exceptions.ProxyError:
                pass  # 本地代理没起来才退直连；经代理超时/出错不退（直连油管必死）
        return requests.request(method, url, **kw)

    # ---------------- 工具函数 ----------------
    def _get(self, url):
        r = self._req('GET', url, headers=self.headers, timeout=15)
        r.encoding = 'utf-8'
        return r.text

    def _initial_data(self, html):
        m = re.search(r'var ytInitialData\s*=\s*(\{.*?\});\s*</script>', html, re.S)
        return json.loads(m.group(1)) if m else {}

    def _walk(self, obj, key, out):
        if isinstance(obj, dict):
            if key in obj:
                out.append(obj[key])
            for v in obj.values():
                self._walk(v, key, out)
        elif isinstance(obj, list):
            for v in obj:
                self._walk(v, key, out)
        return out

    def _is_live(self, node):
        s = json.dumps(node, ensure_ascii=False)
        return ('BADGE_STYLE_LIVE' in s or 'BADGE_STYLE_TYPE_LIVE_NOW' in s
                or '"style": "LIVE"' in s or '"style":"LIVE"' in s)

    def _parse_items(self, data, only_live=True):
        vods, seen = [], set()
        # 新版页面结构
        for lv in self._walk(data, 'lockupViewModel', []):
            vid = lv.get('contentId', '')
            if not vid or vid in seen or len(vid) != 11:
                continue
            if only_live and not self._is_live(lv.get('contentImage', {})):
                continue
            try:
                title = lv['metadata']['lockupMetadataViewModel']['title']['content']
            except Exception:
                title = vid
            seen.add(vid)
            vods.append(self._vod(vid, title, '直播中'))
        # 旧版 / 搜索页结构
        for vr in self._walk(data, 'videoRenderer', []):
            vid = vr.get('videoId', '')
            if not vid or vid in seen:
                continue
            if only_live and not self._is_live(vr):
                continue
            t = vr.get('title', {})
            title = ''.join(r.get('text', '') for r in t.get('runs', [])) or t.get('simpleText', vid)
            seen.add(vid)
            vods.append(self._vod(vid, title, '直播中'))
        return vods

    def _vod(self, vid, title, remark=''):
        return {
            'vod_id': vid,
            'vod_name': title,
            'vod_pic': f'https://i.ytimg.com/vi/{vid}/hqdefault.jpg',
            'vod_remarks': remark,
        }

    # ---------------- 接口 ----------------
    def homeContent(self, filter):
        classes = [{'type_id': h, 'type_name': n} for n, h in self.CHANNELS]
        return {'class': classes}

    def homeVideoContent(self):
        return {'list': self._search('新闻 直播')[:30]}

    def categoryContent(self, tid, pg, filter, extend):
        if str(pg) != '1':
            return {'list': [], 'page': pg, 'pagecount': 1}
        try:
            data = self._initial_data(self._get(f'https://www.youtube.com/{quote(tid)}/streams'))
            vods = self._parse_items(data, only_live=True)
        except Exception:
            vods = []
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}

    def _search(self, key):
        # sp=EgJAAQ%3D%3D 只搜正在直播的视频
        try:
            html = self._get(f'https://www.youtube.com/results?search_query={quote(key)}&sp=EgJAAQ%253D%253D')
            return self._parse_items(self._initial_data(html), only_live=False)
        except Exception:
            return []

    def searchContent(self, key, quick, pg='1'):
        if str(pg) != '1':
            return {'list': [], 'page': pg}
        return {'list': self._search(key), 'page': 1}

    def detailContent(self, ids):
        vid = ids[0]
        title, desc, author = vid, '', ''
        try:
            html = self._get(f'https://www.youtube.com/watch?v={vid}')
            m = re.search(r'"videoDetails":\{"videoId":"[^"]+","title":"((?:[^"\\]|\\.)*)"', html)
            if m:
                title = json.loads('"%s"' % m.group(1))
            m = re.search(r'"shortDescription":"((?:[^"\\]|\\.)*)"', html)
            if m:
                desc = json.loads('"%s"' % m.group(1))[:300]
            m = re.search(r'"ownerChannelName":"((?:[^"\\]|\\.)*)"', html)
            if m:
                author = json.loads('"%s"' % m.group(1))
        except Exception:
            pass
        url, why = self._get_hls(vid)
        desc = ('【播放地址：获取成功】' if url else f'【播放地址获取失败：{why}】') + '\n' + desc
        vod = self._vod(vid, title, '直播')
        vod.update({
            'vod_director': author,
            'vod_content': desc,
            'vod_play_from': 'YouTube直播',
            'vod_play_url': f'{title}${vid}',
        })
        return {'list': [vod]}

    # 依次尝试的客户端：VR / iOS / 电视 / 安卓（谁能给出直播 m3u8 就用谁）
    CLIENTS = [
        ('ANDROID_VR', '28', '1.60.19',
         'com.google.android.apps.youtube.vr.oculus/1.60.19 (Linux; U; Android 12L; eureka-user Build/SQ3A.220605.009.A1) gzip',
         {'deviceMake': 'Oculus', 'deviceModel': 'Quest 3', 'androidSdkVersion': 32,
          'osName': 'Android', 'osVersion': '12L'}),
        ('IOS', '5', '20.10.4',
         'com.google.ios.youtube/20.10.4 (iPhone16,2; U; CPU iOS 18_3_2 like Mac OS X;)',
         {'deviceMake': 'Apple', 'deviceModel': 'iPhone16,2', 'osName': 'iPhone',
          'osVersion': '18.3.2.22D82'}),
        ('TVHTML5', '7', '7.20250312.16.00',
         'Mozilla/5.0 (ChromiumStylePlatform) Cobalt/Version', {}),
        ('ANDROID', '3', '20.10.38',
         'com.google.android.youtube/20.10.38 (Linux; U; Android 14) gzip',
         {'androidSdkVersion': 34, 'osName': 'Android', 'osVersion': '14'}),
    ]

    def _post_json(self, url, body, headers):
        data = json.dumps(body)
        r = self._req('POST', url, data=data, headers=headers, timeout=8)
        return r.json()

    def _best_variant(self, master):
        """解析 master playlist 选最高码率档（封顶 1080p 防 4K 卡），失败退 master。"""
        from urllib.parse import urljoin
        try:
            r = self._req('GET', master, headers={'User-Agent': self.UA}, timeout=8)
            text = r.text or ''
        except Exception:
            return master
        if '#EXT-X-STREAM-INF' not in text:
            return master
        # 音频独立 rendition（EXT-X-MEDIA TYPE=AUDIO / 变体 AUDIO= 属性）时
        # 变体分片只有视频，单回变体必没声，必须回 master 让播放器拼音频轨。
        if re.search(r'#EXT-X-MEDIA:[^\n]*TYPE=AUDIO', text) or 'AUDIO="' in text:
            return master
        cands = []
        lines = [ln.strip() for ln in text.splitlines()]
        for i, ln in enumerate(lines):
            if not ln.startswith('#EXT-X-STREAM-INF'):
                continue
            bw = 0
            m = re.search(r'BANDWIDTH=(\d+)', ln)
            if m:
                bw = int(m.group(1))
            w = h = 0
            m = re.search(r'RESOLUTION=(\d+)x(\d+)', ln)
            if m:
                w, h = int(m.group(1)), int(m.group(2))
            for nxt in lines[i + 1:]:
                if nxt and not nxt.startswith('#'):
                    cands.append((bw, w * h, h, urljoin(master, nxt)))
                    break
        if not cands:
            return master
        under = [c for c in cands if 0 < c[2] <= 1080] or [c for c in cands if c[2] == 0]
        if under:
            return max(under)[3]
        return min(cands, key=lambda c: (c[2], -c[0]))[3]

    def _get_hls(self, vid):
        """返回 (m3u8地址, 失败原因)"""
        reasons = []
        for name, cid, ver, ua, extra in self.CLIENTS:
            client = {'clientName': name, 'clientVersion': ver, 'hl': 'zh-CN', 'gl': 'US'}
            client.update(extra)
            hd = {'User-Agent': ua, 'Content-Type': 'application/json',
                  'X-YouTube-Client-Name': cid, 'X-YouTube-Client-Version': ver,
                  'Origin': 'https://www.youtube.com'}
            try:
                j = self._post_json('https://www.youtube.com/youtubei/v1/player?prettyPrint=false',
                                    {'videoId': vid, 'context': {'client': client}}, hd)
                url = j.get('streamingData', {}).get('hlsManifestUrl', '')
                if url:
                    return self._best_variant(url), ''
                ps = j.get('playabilityStatus', {})
                reasons.append(f"{name}:{ps.get('status', '')} {ps.get('reason', '')}".strip())
            except Exception as e:
                reasons.append(f'{name}:{type(e).__name__} {str(e)[:60]}')
        # 最后再试网页
        try:
            html = self._get(f'https://www.youtube.com/watch?v={vid}')
            m = re.search(r'"hlsManifestUrl":"(.*?)"', html)
            if m:
                return self._best_variant(m.group(1).replace('\\u0026', '&').replace('\\/', '/')), ''
            reasons.append('WEB:网页无m3u8')
        except Exception as e:
            reasons.append(f'WEB:{type(e).__name__}')
        return '', ' | '.join(reasons)

    def playerContent(self, flag, id, vipFlags):
        vid = id
        url, _ = self._get_hls(vid)
        if url:
            return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': url,
                    'header': {'User-Agent': self.UA}}
        # 拿不到 m3u8 时，让 App 用内置网页嗅探
        return {'parse': 1, 'jx': 0, 'playUrl': '', 'url': f'https://m.youtube.com/watch?v={vid}',
                'header': {'User-Agent': self.UA}}

    def liveContent(self, url):
        return ''

    def isVideoFormat(self, url):
        pass

    def manualVideoCheck(self):
        pass

    def localProxy(self, param):
        pass

    def destroy(self):
        pass


# ---------- 龙直播 py 直播源接口 ----------
# 名单行: 频道名,py://youtube_news.py?handle=@TVBSNEWS01|EXO硬解
# 带代理: 频道名,plive://链|EXO硬解?u=py://youtube_news.py?handle=@TVBSNEWS01
# 油管须经代理/VPN，取址和播放都走链。文件放 live/py/
def play(params):
    from urllib.parse import parse_qs, unquote
    q = parse_qs(params or '')
    handle = unquote((q.get('handle') or [''])[0])
    vid = (q.get('vid') or [''])[0]
    sp = Spider()
    if not vid:
        if not handle:
            raise Exception('params need handle or vid')
        data = sp._initial_data(sp._get(f'https://www.youtube.com/{quote(handle)}/streams'))
        vods = sp._parse_items(data, only_live=True)
        if not vods:
            raise Exception(f'{handle} 当前无直播')
        vid = vods[0]['vod_id']
    url, why = sp._get_hls(vid)
    if not url:
        raise Exception(f'取流失败 {why}')
    return {'url': url, 'header': {'User-Agent': Spider.UA}}


def channels():
    return [{'name': n, 'params': 'handle=' + quote(h)} for n, h in Spider.CHANNELS]
