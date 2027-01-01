# -*- coding: utf-8 -*-
# ofiii 歐飛直播 Py 源（龙直播 play/channels + 影视 class Spider 双接口）
# 机制（2026-12-31 经台湾代理实测）: 不用登录。
#   GET https://cdi.ofiii.com/ofiii_cdi/video/urls?device_type=msite
#       &device_id=<uuid>&media_type=channel&asset_id=<cdnCode>&project_num=OFWEB01
#   -> {"asset_urls":["https://cdi.ofiii.com/ocean/video/playlist/<session>/master.m3u8"],
#       "play_ads":true,"session_id":...}
# 广告过滤: 网页开播的几条广告是播放器另调 /ofiii_cdi/video/ad_urls 插的
#   广告 m3u8，与正片分开；py 只取 asset_urls 正片 master，永不调 ad_urls，
#   并校验正片特征（/ocean/video/playlist/ + /master.m3u8），广告流混不进来。
#   正片 master 变体 360/480/720/1080，分片在 hinet CDN live/pool/<cdnCode>/。
# 出口须台湾，境外出口取流会被拦，换代理链即可 py 不用改。
# 名单行: 台名,plive://链|EXO硬解?u=py://ofiii.py?channel=4gtv-4gtv041
import os, sys, json, uuid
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
CHANNELS = [
    (61, '中天新闻台', '4gtv-4gtv009'),
    (10, '中视', '4gtv-4gtv040'),
    (12, '华视', '4gtv-4gtv041'),
    (52, '华视新闻', '4gtv-4gtv052'),
    (60, '中视新闻', '4gtv-4gtv074'),
    (34, '亚洲旅游台', '4gtv-4gtv076'),
    (66, '国会频道1台', '4gtv-4gtv084'),
    (67, '国会频道2台', '4gtv-4gtv085'),
    (43, '东森购物1台', '4gtv-4gtv102'),
    (49, '东森购物2台', '4gtv-4gtv103'),
    (65, '第1商业台', '4gtv-4gtv104'),
    (62, '寰宇新闻台湾台', '4gtv-4gtv156'),
    (57, '寰宇财经台', '4gtv-4gtv158'),
    (194, 'DayStar', 'daystar'),
    (56, '三立新闻iNEWS', 'iNEWS'),
    (15, '好消息', 'litv-ftv16'),
    (14, '好消息2台', 'litv-ftv17'),
    (63, '寰宇新闻台', 'litv-longturn14'),
    (21, '龙华卡通台', 'litv-xinchuang01'),
    (72, '龙华洋片台', 'litv-xinchuang02'),
    (71, '龙华电影台', 'litv-xinchuang03'),
    (46, '龙华日韓台', 'litv-xinchuang11'),
    (45, '龙华偶像台', 'litv-xinchuang12'),
    (40, '龙华戏剧台', 'litv-xinchuang18'),
    (37, 'Smart知识台', 'litv-xinchuang19'),
    (20, 'ELTV生活英语台', 'litv-xinchuang20'),
    (69, '龙华经典台', 'litv-xinchuang21'),
    (41, '台湾戏剧台', 'litv-xinchuang22'),
    (53, '镜电视新闻台', 'mnews'),
    (114, '后宮凌云传', 'ofiii0114'),
    (117, '燦如繁星《1/6即将下架》', 'ofiii0117'),
    (118, '玉簟秋', 'ofiii0118'),
    (132, '真相对话录', 'ofiii0132'),
    (100, '良陳美錦', 'ofiii100'),
    (101, '韶华若錦', 'ofiii101'),
    (102, '朱元璋', 'ofiii102'),
    (103, '三国', 'ofiii103'),
    (104, '武媚娘传奇', 'ofiii104'),
    (48, 'Focus 风采戏剧台', 'ofiii1048'),
    (105, '水龙吟', 'ofiii105'),
    (106, '军师聯盟', 'ofiii106'),
    (107, '军师聯盟2 虎嘯龙吟', 'ofiii107'),
    (108, '国色芳华', 'ofiii108'),
    (84, '絕美地球', 'ofiii1084'),
    (109, '家业', 'ofiii109'),
    (110, '大生意人', 'ofiii110'),
    (111, '倚天屠龙记 2019', 'ofiii111'),
    (112, '錦繡安宁', 'ofiii112'),
    (115, '私藏浪漫', 'ofiii115'),
    (119, '朱雀堂《1/6即将下架》', 'ofiii119'),
    (120, '以爱为营', 'ofiii120'),
    (122, '女神蒙上眼', 'ofiii122'),
    (123, '三十而已', 'ofiii123'),
    (124, '我的真朋友', 'ofiii124'),
    (125, '综艺大集合', 'ofiii125'),
    (126, '豬哥壹級棒', 'ofiii126'),
    (127, '鬼话连篇', 'ofiii127'),
    (128, '医师好辣', 'ofiii128'),
    (129, 'WTO姐妹会', 'ofiii129'),
    (131, '全民星攻略', 'ofiii131'),
    (133, '台湾啟示录', 'ofiii133'),
    (134, '法眼黑与白', 'ofiii134'),
    (135, '天才衝衝衝', 'ofiii135'),
    (140, '木曜4超玩 一日系列', 'ofiii140'),
    (145, '回到20歲', 'ofiii145'),
    (147, '好搭档', 'ofiii147'),
    (150, '台湾灵異事件', 'ofiii150'),
    (151, '包青天 1993版', 'ofiii151'),
    (152, '大轮迴', 'ofiii152'),
    (157, '俗女养成记', 'ofiii157'),
    (16, '空中英语教室HD频道', 'ofiii16'),
    (161, 'NANA《1/6即将下架》', 'ofiii161'),
    (162, '在異世界獲得超强能力的我，在現实世界照样无敵～等級提升改变人生命运～', 'ofiii162'),
    (163, '第一神拳', 'ofiii163'),
    (164, '刀劍神域(中文版)', 'ofiii164'),
    (165, '蜡筆小新(中文版)', 'ofiii165'),
    (166, '我们这一家', 'ofiii166'),
    (167, '獵人(中文版)', 'ofiii167'),
    (168, '中华一番(中文版)', 'ofiii168'),
    (169, '队长小翼(中文版)', 'ofiii169'),
    (170, 'SPY X FAMILY 间諜家家酒', 'ofiii170'),
    (171, 'SPY X FAMILY 间諜家家酒(中文版)', 'ofiii171'),
    (175, '怪医黑傑克TV(中文版)', 'ofiii175'),
    (178, 'JOJO 的奇妙冒险', 'ofiii178'),
    (179, '葬送的芙莉莲', 'ofiii179'),
    (180, '史上最强弟子兼一(中文版)', 'ofiii180'),
    (183, '膽大党', 'ofiii183'),
    (184, '新忍者哈特利', 'ofiii184'),
    (187, '超人力霸王台', 'ofiii187'),
    (188, '超人力霸王剧场版', 'ofiii188'),
    (189, '真珠美人鱼(中文版)', 'ofiii189'),
    (190, '酷洛米的繽紛旅程 (中文版)', 'ofiii190'),
    (192, '生命的赢家《1/6即将下架》', 'ofiii192'),
    (196, '廉政英雄', 'ofiii196'),
    (197, '新兵日记', 'ofiii197'),
    (198, '新兵日记之特战英雄', 'ofiii198'),
    (199, '我的老师叫小贺', 'ofiii199'),
    (201, '大新闻大爆卦', 'ofiii201'),
    (204, '寰宇全视界', 'ofiii204'),
    (209, '台湾最前线', 'ofiii209'),
    (210, '台湾向前行', 'ofiii210'),
    (212, '新闻观测站', 'ofiii212'),
    (22, '哆啦Ａ梦台', 'ofiii22'),
    (225, '好运來', 'ofiii225'),
    (226, '黄金歲月', 'ofiii226'),
    (23, '新哆啦A梦(中文版)', 'ofiii23'),
    (231, '咱的城 咱的市 咱台湾的味', 'ofiii231'),
    (232, '主播凹斗中', 'ofiii232'),
    (233, '大胃王來了！', 'ofiii233'),
    (234, '非凡大探索', 'ofiii234'),
    (235, '台湾1001个故事', 'ofiii235'),
    (236, '詹姆士出走料理', 'ofiii236'),
    (237, '进擊的台湾', 'ofiii237'),
    (238, '世界第一等', 'ofiii238'),
    (239, '台湾第一等', 'ofiii239'),
    (24, '新哆啦A梦(中文版)2台', 'ofiii24'),
    (240, '溢游未盡', 'ofiii240'),
    (241, '台湾真善美', 'ofiii241'),
    (242, '請问今晚住誰家', 'ofiii242'),
    (243, '早餐中国', 'ofiii243'),
    (244, '溢起趣打卡', 'ofiii244'),
    (245, '台湾壹百种味道', 'ofiii245'),
    (246, '中国美食大探索', 'ofiii246'),
    (247, '中国旅游大探索', 'ofiii247'),
    (248, '秘境不思溢', 'ofiii248'),
    (249, '怪奇研究室', 'ofiii249'),
    (25, '毛茸茸亲子台', 'ofiii25'),
    (250, '紓压雷雨声', 'ofiii250'),
    (251, '疗癒下雨声', 'ofiii251'),
    (252, '放鬆的爵士午后', 'ofiii252'),
    (254, '夏日陽光海浪声', 'ofiii254'),
    (255, '大自然流水声', 'ofiii255'),
    (26, '亲子探索台', 'ofiii26'),
    (30, '达摩本草 x 立適康', 'ofiii30'),
    (32, '东森娛乐台', 'ofiii32'),
    (35, '哈哈台', 'ofiii35'),
    (36, '中天亚洲精采台', 'ofiii36'),
    (39, '短剧马拉松', 'ofiii39'),
    (47, 'Yes娛乐', 'ofiii47'),
    (50, '掏掏新闻', 'ofiii50'),
    (51, '2026九合一选举《1/6即将下架》', 'ofiii51'),
    (55, '国际大小事', 'ofiii55'),
    (58, '乡民大学问', 'ofiii58'),
    (59, '民视異言堂', 'ofiii59'),
    (64, '第1财经', 'ofiii64'),
    (73, '周星馳台', 'ofiii73'),
    (74, '歐飞电影台', 'ofiii74'),
    (75, '歐飞动作电影台', 'ofiii75'),
    (76, 'Golden影迷台', 'ofiii76'),
    (77, '劉德华台', 'ofiii77'),
    (78, '香港天王台', 'ofiii78'),
    (79, '华语金选台', 'ofiii79'),
    (81, '全民星攻略 知识开箱', 'ofiii81'),
    (82, 'Focus探索新知台', 'ofiii82'),
    (86, '徐海莉 Hailey', 'ofiii86'),
    (88, '啦啦队獨家专访', 'ofiii88'),
    (89, '泰可爱旋风', 'ofiii89'),
    (91, '演唱会直擊', 'ofiii91'),
    (94, 'ASMR行车纪录', 'ofiii94'),
    (95, 'Freeman @台湾', 'ofiii95'),
    (96, '饕客揪爱吃', 'ofiii96'),
    (97, '人气动漫预告', 'ofiii97'),
    (99, '九九敬老频道', 'ofiii99'),
    (54, '三立新闻LIVE', 'setnews')
]

def _proxies():
    for k in ('https_proxy','HTTPS_PROXY','http_proxy','HTTP_PROXY','all_proxy'):
        v = os.environ.get(k)
        if v: return {'http': v, 'https': v}
    for p in ('files/site_proxy.txt', 'site_proxy.txt'):
        try:
            v = open(p).read().strip()
            if v: return {'http': v, 'https': v}
        except Exception:
            pass
    return None

def _get_json(url):
    h = {'User-Agent': UA, 'Referer': 'https://www.ofiii.com/',
         'Accept': 'application/json, text/plain, */*'}
    if requests is not None:
        r = requests.get(url, headers=h, proxies=_proxies(), timeout=15)
        r.raise_for_status()
        return r.json()
    import urllib.request
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode('utf-8', 'ignore'))

def _is_main_stream(url):
    # 正片特征: cdi.ofiii.com/ocean/video/playlist/<session>/master.m3u8
    # 广告 m3u8 走 ad_urls 接口、路径不同，一律拒
    return ('/ocean/video/playlist/' in url and url.split('?')[0].endswith('/master.m3u8')
            and 'ad' not in url.split('/ocean/')[0].rsplit('/', 1)[-1])

def play(params):
    q = parse_qs(params or '')
    code = (q.get('channel') or q.get('code') or q.get('asset_id') or ['4gtv-4gtv041'])[0]
    url = ('https://cdi.ofiii.com/ofiii_cdi/video/urls?device_type=msite'
           '&device_id=%s&media_type=channel&asset_id=%s&project_num=OFWEB01'
           % (uuid.uuid4(), quote(code, safe='')))
    d = _get_json(url)
    urls = [u for u in (d.get('asset_urls') or []) if _is_main_stream(u)]
    if not urls:
        raise Exception('ofiii no main stream: %s' % str(d)[:200])
    return {'url': urls[0],
            'header': {'User-Agent': UA, 'Referer': 'https://www.ofiii.com/'}}

def channels():
    return [{'name': name, 'params': 'channel=' + code} for no, name, code in CHANNELS]

class Spider(BaseSpider):
    def getName(self): return 'ofiii歐飛'
    def init(self, extend=''): pass
    def homeContent(self, filter):
        return {'class': [{'type_id': 'live', 'type_name': '直播频道'}], 'list': []}
    def categoryContent(self, tid, pg, filter, extend):
        vods = [{'vod_id': code, 'vod_name': name, 'vod_pic': '', 'vod_remarks': str(no)}
                for no, name, code in CHANNELS]
        return {'list': vods, 'page': 1, 'pagecount': 1, 'limit': len(vods), 'total': len(vods)}
    def detailContent(self, ids):
        code = ids[0]
        name = next((n for no, n, c in CHANNELS if c == code), code)
        return {'list': [{'vod_id': code, 'vod_name': name, 'vod_play_from': 'ofiii',
                          'vod_play_url': name + '$' + code}]}
    def searchContent(self, key, quick, pg='1'):
        return {'list': [{'vod_id': code, 'vod_name': name}
                         for no, name, code in CHANNELS if key in name]}
    def playerContent(self, flag, id, vipFlags):
        r = play('channel=' + id)
        return {'parse': 0, 'jx': 0, 'playUrl': '', 'url': r['url'], 'header': r['header']}
    def liveContent(self, url):
        return {'list': [{'name': name, 'url': play('channel=' + code)['url']}
                         for no, name, code in CHANNELS[:1]]}
