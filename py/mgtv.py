# -*- coding: utf-8 -*-
# 芒果TV直播 mgtv Py 源（龙直播 play/channels + 影视 class Spider 双接口）
# 机制（2026-12-31 经国内电信代理实测，海外出口回 2040202 地区限制）:
#   活动列表 GET https://mslp.bz.mgtv.com/v1/epg/turnplay/getLiveActivityList
#     ?_support=10000000&abroad=0&time_zone=-480&version=Msite_5.0&platform=7
#     &callback=livecallback_getLiveActivityList   (callback 必须写死这个)
#   取流 GET https://mslp.bz.mgtv.com/v1/live/source (mslp2/mslp3 备)
#     参数签名: 基础参数+activityId/playType/init_definition/time_zone/auth_mode/
#     deviceId/pre, 按 "key+value" 字符串排序拼接, MD5(密钥+拼接+密钥) 大写。
#     init_definition 决定哪一档 sources[].url 被填充: 从 5 往下试, 取最高有 url 的档。
#   免费场: 720P 可取 (实测湖南卫视新闻栏目 1000607, m3u8 分片 200)。
#   会员/付费场: code=2040352, sources url 全空, 无登录取不到 (实测跨年演唱会)。
#   广告: adParams ad_op=0, m3u8 里无前贴广告分片, 只校验含分片。
# 名单行: 电视台 台名,py://mgtv.py?tv=221|EXO硬解 ; 活动 id=1000607
import os, sys, json, time, hashlib, datetime
from urllib.parse import parse_qs, quote, urlencode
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

UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1'
REFERER = 'https://m.mgtv.com/channel/live/'
HOSTS = ['https://mslp.bz.mgtv.com', 'https://mslp2.bz.mgtv.com', 'https://mslp3.bz.mgtv.com']
SECRET = 'oIM&3&S0&h1wJeqf'
# 电视频道 (桌面版右侧 热门/卫视台/地方台/特色频道 去重 13 台, 2026-12-31 实测
#   全部免费取流 480P; 取流参数 cameraId=台id, activityId 须空)
# 频道列表接口: GET https://mpplive.api.mgtv.com/v1/epg/turnplay/getLiveAssetCategoryList
#   ?version=PCweb_1.0&platform=4&media_asset_id=TVStationAll&buss_id=2000001
#   &_support=10000000&callback=livecallback
TV = [('金鹰卡通', '287'), ('快乐购', '267'), ('湖南经视', '280'),
      ('湖南娱乐', '344'), ('湖南电影', '221'), ('湖南都市', '346'),
      ('湖南电视剧', '484'), ('金鹰纪实', '316'), ('湖南爱晚', '261'),
      ('国际频道', '229'), ('快乐垂钓', '218'), ('长沙新闻综合', '269'),
      ('长沙政法', '254')]
# 常驻活动: 湖南卫视新闻栏目 (滚动播出, 免费 720P)
ROLLING = [('湖南卫视新闻栏目', '1000607')]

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

def _jsonp(txt):
    return json.loads(txt[txt.find('{'):txt.rfind('}') + 1])

def _signed(extra):
    p = {'cxid': '', 'uid': '', 'token': '', 'platform': 7, 'appVersion': '2.6.8',
         'clientKey': 'msite', 'build': '20170926', 'timestamp': int(time.time()),
         'abroad': 0}
    p.update(extra)
    items = sorted('%s%s' % (k, v) for k, v in p.items())
    p['sign'] = hashlib.md5((SECRET + ''.join(items) + SECRET).encode()).hexdigest().upper()
    p['_support'] = '10000000'
    return p

def _activities():
    url = (HOSTS[0] + '/v1/epg/turnplay/getLiveActivityList?_support=10000000&abroad=0'
           '&time_zone=-480&version=Msite_5.0&platform=7'
           '&callback=livecallback_getLiveActivityList')
    d = _jsonp(_get(url))
    return (d.get('data') or {}).get('activity_lives') or []

def _source(aid, definition, tv=False):
    extra = {'cameraId': aid, 'activityId': ''} if tv else {'activityId': aid}
    extra.update({'playType': 1, 'init_definition': definition,
                  'time_zone': -480, 'auth_mode': 0, 'deviceId': '', 'pre': ''})
    p = _signed(extra)
    p['callback'] = 'live_source_callback'
    last = None
    for host in HOSTS:
        try:
            return _jsonp(_get(host + '/v1/live/source?' + urlencode(p)))
        except Exception as e:
            last = e
    raise last

def play(params):
    q = parse_qs(params or '')
    tv = bool(q.get('tv'))
    aid = (q.get('tv') or q.get('id') or ['1000607'])[0]
    header = {'User-Agent': UA, 'Referer': REFERER}
    best = None
    for definition in (5, 4, 3, 2, 1, 0):
        d = _source(aid, definition, tv)
        code = d.get('code')
        if code == 2040352:
            raise Exception('mgtv 会员/付费直播, 未登录取不到流')
        if code == 2040202:
            raise Exception('mgtv 地区限制, 须国内出口')
        data = d.get('data') or {}
        for s in data.get('sources') or []:
            if s.get('url') and '.m3u8' in s['url']:
                if best is None or (s.get('definition') or 0) > best[0]:
                    best = (s.get('definition') or 0, s['url'])
        if best and best[0] >= definition:
            break
    if not best:
        raise Exception('mgtv no stream id=%s' % aid)
    return {'url': best[1], 'header': header}

def _tv_channels():
    # 现拉频道列表, 拉不到用写死 13 台
    try:
        url = ('https://mpplive.api.mgtv.com/v1/epg/turnplay/getLiveAssetCategoryList'
               '?version=PCweb_1.0&platform=4&media_asset_id=TVStationAll'
               '&buss_id=2000001&_support=10000000&callback=livecallback')
        d = _jsonp(_get(url))
        out, seen = [], set()
        for c in (d.get('data') or {}).get('category') or []:
            for ch in c.get('channels') or []:
                cid = str(ch.get('id') or '')
                if cid and cid not in seen:
                    seen.add(cid)
                    out.append((ch.get('name') or cid, cid))
        if out:
            return out
    except Exception:
        pass
    return TV

def channels():
    out = [{'name': n, 'params': 'tv=' + i} for n, i in _tv_channels()]
    out += [{'name': n, 'params': 'id=' + i} for n, i in ROLLING]
    seen = {i for n, i in ROLLING}
    try:
        tz = datetime.timezone(datetime.timedelta(hours=8))
        now = datetime.datetime.now(tz).strftime('%Y-%m-%d %H:%M:%S')
        for a in _activities():
            aid = str(a.get('id') or '')
            if not aid or aid in seen:
                continue
            if (a.get('begin_time') or '') <= now <= (a.get('end_time') or ''):
                name = (a.get('name') or aid).replace(',', ' ').replace('，', ' ')
                out.append({'name': name, 'params': 'id=' + aid})
                seen.add(aid)
    except Exception:
        pass
    return out

class Spider(BaseSpider):
    def getName(self): return '芒果TV直播'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'live', 'type_name': '直播频道'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': c['params'], 'vod_name': c['name'], 'vod_pic': '', 'vod_remarks': ''}
                for c in channels()]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        name = next((c['name'] for c in channels() if c['params'] == ids[0]), ids[0])
        return {'list': [{'vod_id': ids[0], 'vod_name': name, 'vod_play_from': 'mgtv',
                          'vod_play_url': name + '$' + ids[0]}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': c['params'], 'vod_name': c['name']}
                         for c in channels() if key in c['name']]}
    def playerContent(self, flag, id, vipFlags):
        r = play(id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'], 'header': r['header']}
