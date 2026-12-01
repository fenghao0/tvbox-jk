# TVBox 配置地址（自动生成）

生成时间：2026-12-01 08:48 (UTC+8)　上游数据更新：2026-12-01 08:43 UTC+8

> **口径说明**：这里的「可用」指**从本机网络出口**能否取到数据，
> 不代表源站在全球范围内是否可用。换网络环境数字会明显变化。

源数量：去重后共 **352** 个，本轮实测通过 **142** 个，兜底保留 **0** 个，不可用 **210** 个。验活版合计 **142** 个（**40.3%**）。

失败分层：`TLS` 96　`HTTP` 69　`CONTENT` 33　`TCP` 11　`NET` 1

## 推荐：验活版

```
https://cdn.jsdelivr.net/gh/fenghao0/tvbox-jk@main/config/tvbox-ok.json
```

## 全量版（包含暂时不可用的源）

```
https://cdn.jsdelivr.net/gh/fenghao0/tvbox-jk@main/config/tvbox-all.json
```

## 跟踪快照（机器可读）

```
https://cdn.jsdelivr.net/gh/fenghao0/tvbox-jk@main/config/status.json
```

## GitHub 原始直链（备用）

```
https://raw.githubusercontent.com/fenghao0/tvbox-jk/main/config/tvbox-ok.json
```

## 更新与验活说明

- 每天 4 次（北京 07:00 / 12:00 / 18:00 / 23:00）在本机同步上游并验活，结果推送到本仓库。
- 验活口径：请求接口 `?ac=list`，解析出 CMS JSON（含 list/class）或 XML（含 list 节点）才算通过。
- 同一 API 只测一次；同一域名的源串行探测，避免触发源站限速。
- 自适应超时：首次 10s，超时类失败再放宽到 25s 重试——慢但能用的源不再被误杀。
- 失败按层记录（DNS / TCP / TLS / HTTP / CONTENT），区分「域名没了」「握手被重置」「网页拦截」。
- 兜底只针对临时性失败（超时/重置/5xx）；DNS 失败、端口拒连、4xx 属确定性死亡，不保留。

## 本轮实测可用源（142）

| # | 名称 | API | 响应 | 分类 | 条目 | 历史可用率 |
|---|---|---|---|---|---|---|
| 1 | 奥斯卡 \| 采集 | `https://aosikazy.com/api.php/provide/vod/` | 2500ms | 28 | 50 | 73% |
| 2 | 奶香 \| 采集 | `https://naixxzy.com/api.php/provide/vod/` | 12467ms | 33 | 50 | 82% |
| 3 | 🚀奶香 | `https://naixxzy.com/api.php/provide/vod/at/json` | 12281ms | 33 | 50 | 100% |
| 4 | www.heiliaozyapi.com | `https://www.heiliaozyapi.com/api.php/provide/vod` | 2687ms | 24 | 50 | 100% |
| 5 | 91md91麻豆 | `https://91md.me/api.php/provide/vod/` | 1686ms | 20 | 30 | 73% |
| 6 | madouse麻豆視頻 | `http://madouse.la/api.php/provide/vod/` | 2641ms | 8 | 30 | 100% |
| 7 | ★91麻豆②(直连) | `http://bt4.cc/api.php/provide/vod/from/mdm3u8/` | 2469ms | 20 | 30 | 100% |
| 8 | 91md麻豆視頻 | `http://91md.me/api.php/provide/vod/` | 1563ms | 20 | 30 | 100% |
| 9 | 91md91麻豆 | `https://91md.me/api.php/provide/vod/at/json` | 2062ms | 20 | 30 | 100% |
| 10 | 91md | `https://91md.me/api.php/provide/vod/from/mdm3u8/` | 2000ms | 20 | 30 | 100% |
| 11 | 猫眼资源┃采集 | `https://api.maoyanapi.top/api.php/provide/vod/` | 3344ms | 53 | 30 | 100% |
| 12 | 🕹️淘片┃采集 | `https://taopianapi.com/cjapi/mc/vod/json.html` | 4062ms | 30 | 30 | 100% |
| 13 | 🚀精东 | `http://chujia.cc/api.php/provide/vod/from/m3u8/` | 2125ms | 8 | 30 | 100% |
| 14 | vnzyz.com | `https://vnzyz.com/api.php/provide/vod` | 3436ms | 21 | 20 | 27% |
| 15 | 爱奇艺┃采集 | `https://iqiyizyapi.com/api.php/provide/vod/` | 4344ms | 43 | 20 | 36% |
| 16 | xingba222.com | `https://xingba222.com/api.php/provide/vod` | 3141ms | 42 | 20 | 46% |
| 17 | 精品 \| 采集 | `https://www.jingpinx.com/api.php/provide/vod/` | 4265ms | 29 | 20 | 46% |
| 18 | bhziyuan.com | `https://bhziyuan.com/api.php/provide/vod` | 1765ms | 23 | 20 | 46% |
| 19 | 创享 \| 采集 | `https://ys.cxkjg.cn/api/provide/vod/` | 17937ms | 9 | 20 | 50% |
| 20 | 鸡坤 \| 采集 | `https://jkunzyapi.com/api.php/provide/vod/` | 1375ms | 25 | 20 | 55% |
| 21 | 非凡资源·api┃采集 | `https://api.ffzyapi.com/api.php/provide/vod/` | 2547ms | 31 | 20 | 55% |
| 22 | lbapi9乐播资源 | `https://lbapi9.com/api.php/provide/vod/` | 1968ms | 17 | 20 | 55% |
| 23 | 🦄桃花资源｜🔞 | `https://thzy1.me/api.php/provide/vod/` | 4483ms | 15 | 20 | 55% |
| 24 | 🚀155 | `https://155api.com/api.php/provide/vod/` | 1594ms | 24 | 20 | 64% |
| 25 | beiyong.slapibf.com | `https://beiyong.slapibf.com/api.php/provide/vod` | 2875ms | 42 | 20 | 73% |
| 26 | AV-souav资源 | `https://api.souavzy.vip/api.php/provide/vod` | 2030ms | 103 | 20 | 73% |
| 27 | 黄色资源啊啊 | `https://hsckzy888.com/api.php/provide/vod` | 1922ms | 41 | 20 | 73% |
| 28 | 丫丫资源 | `https://cj.yayazy.net/api.php/provide/vod` | 2937ms | 59 | 20 | 73% |
| 29 | hsckzy.xyz | `https://hsckzy.xyz/api.php/provide/vod` | 1907ms | 41 | 20 | 82% |
| 30 | 辣椒 \| 采集 | `https://apilj.com/api.php/provide/vod/` | 2452ms | 30 | 20 | 82% |
| 31 | 🚀森林1 | `https://slapibf.com/api.php/provide/vod/` | 2125ms | 42 | 20 | 82% |
| 32 | 性吧资源 | `https://xingba111.com/api.php/provide/vod` | 1937ms | 42 | 20 | 82% |
| 33 | 百度资源 | `https://api.apibdzy.com/api.php/provide/vod` | 2827ms | 54 | 20 | 82% |
| 34 | 非凡资源·cj┃采集 | `https://cj.ffzyapi.com/api.php/provide/vod/` | 1952ms | 31 | 20 | 91% |
| 35 | shayuapi鲨鱼资源 | `https://shayuapi.com/api.php/provide/vod/` | 5827ms | 22 | 20 | 100% |
| 36 | fhapi9番号资源 | `http://fhapi9.com/api.php/provide/vod/` | 2452ms | 32 | 20 | 100% |
| 37 | fhapi9番号资源 | `http://fhapi9.com/api.php/provide/vod/at/json` | 1766ms | 32 | 20 | 100% |
| 38 | 🦄黄色仓库(旧)｜🔞 | `https://hsckzy.vip/api.php/provide/vod/` | 2140ms | 41 | 20 | 100% |
| 39 | apilj辣椒资源 | `https://apilj.com/api.php/provide/vod/at/json/` | 2875ms | 30 | 20 | 100% |
| 40 | lovedan艾旦 | `https://lovedan.net/api.php/provide/vod/` | 2109ms | 70 | 20 | 100% |
| 41 | 💕jkun(直连) | `https://jkunzyapi.com/api.php/provide/vod/?ac=list` | 1765ms | 25 | 20 | 100% |
| 42 | ckzyCK资源 | `https://ckzy.me/api.php/provide/vod/` | 1765ms | 2 | 20 | 100% |
| 43 | 大奶子 \| 采集 | `https://apidanaizi.com/api.php/provide/vod` | 2344ms | 36 | 20 | 100% |
| 44 | ★精品下(直连) | `http://www.jingpinx.com/api.php/provide/vod/?ac=list` | 2577ms | 29 | 20 | 100% |
| 45 | apilj辣椒 | `http://apilj.com/api.php/provide/vod/at/json/` | 1375ms | 30 | 20 | 100% |
| 46 | 艾旦 \| 采集 | `https://www.lovedan.net/api.php/provide/vod/` | 2733ms | 70 | 20 | 100% |
| 47 | ♥森林(直连) | `https://slapibf.com/api.php/provide/vod/?ac=list` | 2655ms | 42 | 20 | 100% |
| 48 | 💕越南(直连) | `https://vnzyz.com/api.php/provide/vod/?ac=list` | 3280ms | 21 | 20 | 100% |
| 49 | 辣椒(FQ) | `https://apilj.com/api.php/provide/vod/at/json/?ac=list` | 3265ms | 30 | 20 | 100% |
| 50 | 大地资源网络 | `https://dadiapi.com/api.php/provide/vod` | 2891ms | 29 | 20 | 100% |
| 51 | Ck资源 | `https://ckzy.me/api.php/provide/vod/?ac=list` | 2047ms | 2 | 20 | 100% |
| 52 | 🚀深林 | `https://slapibf.com/api.php/provide/vod/at/json` | 2921ms | 42 | 20 | 100% |
| 53 | api.1080zyku.com┃采集 | `http://api.1080zyku.com/inc/api.php/provide/vod/` | 2391ms | 62 | 20 | 100% |
| 54 | caiji.kuaichezy.org | `https://caiji.kuaichezy.org/api.php/provide/vod` | 2890ms | 59 | 20 | 100% |
| 55 | 红牛资源·hongniuzy2┃采集 | `https://www.hongniuzy2.com/api.php/provide/vod/` | 1452ms | 44 | 20 | 100% |
| 56 | 红牛资源·hongniuzy3┃采集 | `https://www.hongniuzy3.com/api.php/provide/vod/` | 2217ms | 44 | 20 | 100% |
| 57 | cj.lzcaiji.com┃采集 | `https://cj.lzcaiji.com/api.php/provide/vod/` | 2656ms | 40 | 20 | 100% |
| 58 | 360zyzz.com┃采集 | `https://360zyzz.com/api.php/provide/vod/` | 2437ms | 51 | 20 | 100% |
| 59 | subocj.com┃采集 | `https://subocj.com/api.php/provide/vod/` | 1625ms | 44 | 20 | 100% |
| 60 | api.douapi.cc | `https://api.douapi.cc/api.php/provide/vod` | 2375ms | 28 | 20 | 100% |
| 61 | 影视 \| 非凡[直连] | `http://ffzy.tv/api.php/provide/vod/` | 1343ms | 31 | 20 | 100% |
| 62 | 影视 \| 极速[直连] | `https://jszyapi.com/api.php/provide/vod/?ac=list` | 1672ms | 48 | 20 | 100% |
| 63 | 影视 \| 暴風[直连] | `https://bfzyapi.com/api.php/provide/vod/?ac=list` | 2186ms | 49 | 20 | 100% |
| 64 | 影视 • 尤酷[直连] | `https://api.ukuapi.com/api.php/provide/vod/?ac=list` | 2937ms | 29 | 20 | 100% |
| 65 | 二月红·🍀┃非凡┃资源 | `http://ffzy5.tv/api.php/provide/vod` | 1906ms | 31 | 20 | 100% |
| 66 | souav \| 采集 | `https://api.souavzy.vip/api.php/provide/vod/?ac=list` | 2483ms | 103 | 20 | 100% |
| 67 | wujinapi无尽 | `https://api.wujinapi.cc/api.php/provide/vod` | 1515ms | 63 | 20 | 100% |
| 68 | iKun资源┃采集 | `https://ikunzyapi.com/api.php/provide/vod/` | 1905ms | 53 | 20 | 100% |
| 69 | U酷资源88┃采集 | `https://api.ukuapi88.com/api.php/provide/vod/` | 1609ms | 29 | 20 | 100% |
| 70 | 影视 \| 电影天堂 | `http://caiji.dyttzyapi.com/api.php/provide/vod` | 1406ms | 32 | 20 | 100% |
| 71 | 360资源┃采集 | `https://360zy.com/api.php/provide/vod/` | 2342ms | 51 | 20 | 100% |
| 72 | ♾️┃无尽┃采集 | `https://api.wujinapi.com/api.php/provide/vod/` | 1469ms | 63 | 20 | 100% |
| 73 | ♥155(直连) | `https://155api.com/api.php/provide/vod/?ac=list` | 1484ms | 24 | 20 | 100% |
| 74 | 无尽资源·api | `https://api.wujinapi.me/api.php/provide/vod` | 1467ms | 63 | 20 | 100% |
| 75 | 暴风资源┃采集 | `https://bfzyapi.com/api.php/provide/vod/` | 1452ms | 49 | 20 | 100% |
| 76 | 量子资源┃采集 | `https://cj.lziapi.com/api.php/provide/vod/` | 2452ms | 40 | 20 | 100% |
| 77 | 樱花资源┃采集 | `https://m3u8.apiyhzy.com/api.php/provide/vod/` | 2187ms | 33 | 20 | 100% |
| 78 | 魔都资源┃采集 | `https://www.mdzyapi.com/api.php/provide/vod/` | 1922ms | 42 | 20 | 100% |
| 79 | 光速资源┃采集 | `https://api.guangsuapi.com/api.php/provide/vod/` | 1437ms | 44 | 20 | 100% |
| 80 | 极速资源┃采集 | `https://jszyapi.com/api.php/provide/vod/` | 1968ms | 48 | 20 | 100% |
| 81 | 茅台资源┃采集 | `https://caiji.maotaizy.cc/api.php/provide/vod/` | 3905ms | 54 | 20 | 100% |
| 82 | 虎牙资源┃采集 | `https://www.huyaapi.com/api.php/provide/vod/` | 1562ms | 44 | 20 | 100% |
| 83 | 豪华资源┃采集 | `https://hhzyapi.com/api.php/provide/vod/` | 1420ms | 48 | 20 | 100% |
| 84 | 速博资源┃采集 | `https://subocaiji.com/api.php/provide/vod/` | 1952ms | 44 | 20 | 100% |
| 85 | U酷资源┃采集 | `https://api.ukuapi.com/api.php/provide/vod/` | 2891ms | 29 | 20 | 100% |
| 86 | 如意资源┃采集 | `https://cj.rycjapi.com/api.php/provide/vod/` | 2625ms | 39 | 20 | 100% |
| 87 | 金鹰点播┃采集 | `https://jinyingzy.com/api.php/provide/vod/` | 1890ms | 44 | 20 | 100% |
| 88 | 金鹰资源┃采集 | `https://jyzyapi.com/api.php/provide/vod/` | 1452ms | 44 | 20 | 100% |
| 89 | 天涯影视┃采集 | `https://tyyszyapi.com/api.php/provide/vod/` | 2000ms | 39 | 20 | 100% |
| 90 | 天涯资源┃采集 | `https://tyyszy.com/api.php/provide/vod/` | 1812ms | 39 | 20 | 100% |
| 91 | 🐉┃索尼┃高清 | `https://suoniapi.com/api.php/provide/vod/?ac=list` | 2047ms | 61 | 20 | 100% |
| 92 | 🥗┃非凡┃资源 | `http://ffzy1.tv/api.php/provide/vod/` | 1375ms | 31 | 20 | 100% |
| 93 | 🥑┃量子┃资源 | `https://lzizy1.com/api.php/provide/vod/` | 1687ms | 40 | 20 | 100% |
| 94 | 影视 \| 天涯 | `http://tyyszy.com/api.php/provide/vod` | 2172ms | 39 | 20 | 100% |
| 95 | 影视 \| 建安 | `http://154.219.117.232:9981/jacloudapi.php/provide/vod` | 1250ms | 21 | 20 | 100% |
| 96 | 量子资源(切) | `http://cj.lziapi.com/api.php/provide/vod/` | 1500ms | 40 | 20 | 100% |
| 97 | 闪电资源(切) | `http://sdzyapi.com/api.php/provide/vod/` | 2250ms | 59 | 20 | 100% |
| 98 | 新浪资源(切) | `http://api.xinlangapi.com/xinlangapi.php/provide/vod/` | 1625ms | 48 | 20 | 100% |
| 99 | 🎥┃豪华┃资源 | `https://hhzyapi.com/api.php/provide/vod/?ac=list` | 1422ms | 48 | 20 | 100% |
| 100 | 🎥┃索尼┃资源 | `https://suoniapi.com/api.php/provide/vod/` | 2047ms | 61 | 20 | 100% |
| 101 | 无尽 \| 采集 | `https://api.wujinapi.net/api.php/provide/vod/` | 2093ms | 63 | 20 | 100% |
| 102 | 新浪 \| 采集 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/` | 2530ms | 48 | 20 | 100% |
| 103 | 优质 \| 采集 | `https://api.yyzy-tv.vip/inc/apijson.php` | 2265ms | 62 | 20 | 100% |
| 104 | ❤ikun资源 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/at/json` | 2031ms | 53 | 20 | 100% |
| 105 | 金鹰资源(切) | `http://jinyingzy.com/provide/vod` | 1390ms | 44 | 20 | 100% |
| 106 | AV \| 采集 | `https://api.souavzy.vip/api.php/provide/vod/at/json` | 2047ms | 103 | 20 | 100% |
| 107 | 滴滴 \| 采集 | `https://api.ddapi.cc/api.php/provide/vod/` | 2140ms | 28 | 20 | 100% |
| 108 | 火速 \| 采集 | `https://api.huosuapi.cc/api.php/provide/vod/` | 2295ms | 6 | 20 | 100% |
| 109 | 嘿嘿 \| 采集 | `https://api.heiapi.cc/api.php/provide/vod/` | 2750ms | 65 | 20 | 100% |
| 110 | 💕乐播(直连) | `https://lbapi9.com/api.php/provide/vod/?ac=list` | 2062ms | 17 | 20 | 100% |
| 111 | ♥滴滴(直连) | `https://api.ddapi.cc/api.php/provide/vod/?ac=list` | 2062ms | 28 | 20 | 100% |
| 112 | ★废柴(直连) | `http://fhapi9.com/api.php/provide/vod/?ac=list` | 1327ms | 32 | 20 | 100% |
| 113 | 🦄国产资源｜🔞 | `https://fqzy.me//api.php/provide/vod/?ac=list` | 4547ms | 29 | 20 | 100% |
| 114 | 索尼-闪电资源 | `https://xsd.sdzyapi.com/api.php/provide/vod` | 2905ms | 59 | 20 | 100% |
| 115 | 🌪️暴风影音 | `https://app.bfzyapi.com/api.php/provide/vod/` | 2327ms | 49 | 20 | 100% |
| 116 | 🎏百度┃采集 | `https://api.apibdzy.com/api.php/provide/vod/?ac=list` | 2952ms | 54 | 20 | 100% |
| 117 | ️天堂┃采集 | `http://caiji.dyttzyapi.com/api.php/provide/vod/from/dyttm3u8/at/m3u8/` | 1766ms | 32 | 20 | 100% |
| 118 | 非凡┃影视 | `http://cj.ffzyapi.com/api.php/provide/vod` | 1812ms | 31 | 20 | 100% |
| 119 | 🐯虎牙采集 | `https://www.huyaapi.com/api.php/provide/vod/from/hym3u8` | 1375ms | 44 | 20 | 100% |
| 120 | ❤新浪资源 | `https://api.xinlangapi.com/xinlangapi.php/provide//vod/` | 2391ms | 48 | 20 | 100% |
| 121 | ❤优质资源 | `https://api.1080zyku.com/inc/api_mac10.php?ac=list` | 2781ms | 62 | 20 | 100% |
| 122 | 🌀皇冠快播 | `https://hong.hgyx.vip/api.php/provide/vod/` | 3750ms | 5 | 20 | 100% |
| 123 | 光速｜采集 | `http://api.guangsuapi.com/api.php/provide/vod/` | 2469ms | 44 | 20 | 100% |
| 124 | 索尼┃资源 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8/` | 2047ms | 61 | 20 | 100% |
| 125 | 如意资源 | `https://cj.rycjapi.com/api.php/provide/vod/?ac=list` | 2125ms | 39 | 20 | 100% |
| 126 | 魔都资源 | `https://www.mdzyapi.com/api.php/provide/vod/?ac=list` | 2297ms | 42 | 20 | 100% |
| 127 | 速博资源 | `https://subocaiji.com/api.php/provide/vod/?ac=list` | 1890ms | 44 | 20 | 100% |
| 128 | 西瓜资源 | `https://xiguazy.tv/api.php/provide/vod/` | 2187ms | 43 | 20 | 100% |
| 129 | 大众影视 | `https://cdn.dzzyapi.com/api.php/provide/vod/` | 1937ms | 32 | 20 | 100% |
| 130 | 最大资源 | `https://api.zuidapi.com/api.php/provide/vod/?ac=list` | 2312ms | 59 | 20 | 100% |
| 131 | 最大点播 | `https://zuidazy.me/api.php/provide/vod` | 3031ms | 59 | 20 | 100% |
| 132 | 魔都动漫 | `https://caiji.moduapi.cc/api.php/provide/vod` | 2469ms | 42 | 20 | 100% |
| 133 | 最大资源 | `https://api.zuidapi.com/api.php/provide/vod` | 2125ms | 59 | 20 | 100% |
| 134 | 闪电资源 | `https://sdzyapi.com/api.php/provide/vod` | 3422ms | 59 | 20 | 100% |
| 135 | 牛牛点播 | `https://api.niuniuzy.me/api.php/provide/vod` | 2688ms | 59 | 20 | 100% |
| 136 | 非凡2 | `https://ffzy.tv/api.php/provide/vod/` | 2250ms | 31 | 20 | 100% |
| 137 | IK | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/` | 1859ms | 53 | 20 | 100% |
| 138 | 🚀玉兔 | `https://apiyutu.com/api.php/provide/vod/` | 1969ms | 25 | 10 | 27% |
| 139 | 🦄lsb资源｜🔞 | `https://apilsbzy1.com/api.php/provide/vod/` | 1890ms | 25 | 10 | 36% |
| 140 | 💕老色逼(直连) | `https://apilsbzy1.com/api.php/provide/vod/?ac=list` | 2218ms | 25 | 10 | 100% |
| 141 | 🚀玉兔 | `https://apiyutu.com/api.php/provide/vod/at/json` | 1672ms | 25 | 10 | 100% |
| 142 | 🚀色猫 | `https://caiji.semaozy.net/inc/apijson_vod.php/` | 1937ms | 27 | 0 | 100% |

### 空库源（1）：能连上但无内容，壳里会显示「暂无数据」

- 🚀色猫 `https://caiji.semaozy.net/inc/apijson_vod.php/`

## 4K 内容（16 个源有 4K 分类，其中 14 个有货）

> 这里查的是**分类/备注层面有没有 4K 内容**，不是解码验证视频实际分辨率。
> 「空壳」指分类存在但一条内容都没有——壳里点进去就是空白。

| 源 | 4K 分类 | 该类条目数 | 备注 |
|---|---|---|---|
| vnzyz.com | 4K岛国 | 1659 | `https://vnzyz.com/api.php/provide/vod` |
| 💕越南(直连) | 4K岛国 | 1659 | `https://vnzyz.com/api.php/provide/vod/?ac=list` |
| 🐉┃索尼┃高清 | 4K电影 | 838 | `https://suoniapi.com/api.php/provide/vod/?ac=list` |
| 🎥┃索尼┃资源 | 4K电影 | 838 | `https://suoniapi.com/api.php/provide/vod/` |
| 索尼┃资源 | 4K电影 | 838 | `https://suoniapi.com/api.php/provide/vod/from/snm3u8/` |
| caiji.kuaichezy.org | 4K电影 | 256 | `https://caiji.kuaichezy.org/api.php/provide/vod` |
| 牛牛点播 | 4K电影 | 253 | `https://api.niuniuzy.me/api.php/provide/vod` |
| 丫丫资源 | 4K电影 | 243 | `https://cj.yayazy.net/api.php/provide/vod` |
| 最大资源 | 4K电影 | 212 | `https://api.zuidapi.com/api.php/provide/vod/?ac=list` |
| 最大点播 | 4K电影 | 212 | `https://zuidazy.me/api.php/provide/vod` |
| 最大资源 | 4K电影 | 212 | `https://api.zuidapi.com/api.php/provide/vod` |
| 闪电资源(切) | 4K电影 | 166 | `http://sdzyapi.com/api.php/provide/vod/` |
| 索尼-闪电资源 | 4K电影 | 166 | `https://xsd.sdzyapi.com/api.php/provide/vod` |
| 闪电资源 | 4K电影 | 166 | `https://sdzyapi.com/api.php/provide/vod` |

### 4K 空壳源（2）：有分类但无内容

- 🎏百度┃采集（4K电影）
- 百度资源（4K电影）

## 建议剔除（41）：连续失败 ≥3 次且历史可用率 <30%

- **sexnguon色南国资源**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://api.sexnguon.com/api.php/provide/vod/`
- **zy.jinchancaiji.com┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://zy.jinchancaiji.com/api.php/provide/vod/`
- **caiji.dbzy5.com┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://caiji.dbzy5.com/api.php/provide/vod/`
- **vs.okcdn100.top┃采集**（连续失败 11 次，历史可用率 0%，HTTP_404） `https://vs.okcdn100.top/api.php/provide/vod/`
- **www.yyzywcj.com┃采集**（连续失败 11 次，历史可用率 0%，TLS_CERT） `https://www.yyzywcj.com/api.php/provide/vod/`
- **卧龙资源·wolongzyw┃采集**（连续失败 11 次，历史可用率 0%，HTML） `https://wolongzyw.com/api.php/provide/vod/`
- **to.to-long.com┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://to.to-long.com/api.php/provide/vod/`
- **www.fantuan.tv┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://www.fantuan.tv/api.php/provide/vod/`
- **www.heimuer.tv┃采集**（连续失败 11 次，历史可用率 0%，TLS_CERT） `https://www.heimuer.tv/api.php/provide/vod/`
- **卧龙资源·collect┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://collect.wolongzy.cc/api.php/provide/vod/`
- **豆瓣资源·caiji┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://caiji.dbzy.tv/api.php/provide/vod/`
- **zy.sh0o.cn┃采集**（连续失败 11 次，历史可用率 0%，CONN_ABORTED） `https://zy.sh0o.cn/api.php/provide/vod/`
- **豆瓣资源·dbzy┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://dbzy.tv/api.php/provide/vod/`
- **a.uezy.pw┃采集**（连续失败 11 次，历史可用率 0%，HTML） `https://a.uezy.pw/api.php/provide/vod/`
- **fqzy4.me┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://fqzy4.me/api.php/provide/vod/`
- **快播资源网站┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://gayapi.com/api.php/provide/vod/`
- **华为吧资源┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://huawei8.live/api.php/provide/vod/`
- **小猫咪资源┃采集**（连续失败 11 次，历史可用率 0%，TLS_EOF） `https://zy.xmm.hk/api.php/provide/vod/`
- **金马资源网┃采集**（连续失败 11 次，历史可用率 0%，TIMEOUT） `https://api.jmzy.com/api.php/provide/vod/`
- **黑木耳点播┃采集**（连续失败 11 次，历史可用率 0%，HTML） `https://json02.heimuer.xyz/api.php/provide/vod/`

## 本轮未通过验活（210）

| 源 | 结果 | 层级 | 原因 |
|---|---|---|---|
| sexnguon色南国资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| siwazyw丝袜资源 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| siwazyw丝袜 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| 🈶色南国 | HTTP_502 | HTTP | HTTP 502 |
| 🔷小丝袜 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🚀丝袜 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🚀湿园 | UNKNOWN | CONTENT | - |
| zy.jinchancaiji.com┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| caiji.dbzy5.com┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| vs.okcdn100.top┃采集 | HTTP_404 | HTTP | HTTP 404 |
| www.yyzywcj.com┃采集 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| 卧龙资源·wolongzyw┃采集 | HTML | CONTENT | - |
| to.to-long.com┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| www.fantuan.tv┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| www.heimuer.tv┃采集 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| api.souavzyw.net | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 卧龙资源·collect┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| jializyzapi佳丽资源 | HTTP_502 | HTTP | HTTP 502 |
| jializyzapi佳丽资源 | HTTP_502 | HTTP | HTTP 502 |
| kudouzy酷豆资源(切) | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 豆瓣资源·caiji┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| zy.sh0o.cn┃采集 | CONN_ABORTED | TCP | 连接被本机/对端中止：[WinError 10053] 你的主机中的软件中止了一个已建立的连接。 |
| caomeiapi草莓资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| huakuiapi花魁资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| jializyzapi佳丽 | CONN_ABORTED | TCP | 连接被本机/对端中止：[WinError 10053] 你的主机中的软件中止了一个已建立的连接。 |
| naichaapi奶茶资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| sewozyapi色窝资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 影视 • 卧龙资源[直连] | HTML | CONTENT | - |
| 豆瓣资源·dbzy┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| a.uezy.pw┃采集 | HTML | CONTENT | - |
| feifei67CK资源 | HTML | CONTENT | - |
| yikanapi易看资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| fqzy4.me┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 523zyw523资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| apilyzy老鸭资源 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| apilyzy老鸭资源 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| apilyzy老鸭资源 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| apittzy探探资源 | HTML | CONTENT | - |
| kudian70酷倫理 | HTTP_502 | HTTP | HTTP 502 |
| kudian70酷伦理 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| kudian70酷伦理 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| kudouzy酷豆资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| kudouzy酷豆资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| putaozy葡萄资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| sewozyapi色窝 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔃cokemv(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃LIBVIO(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃AnFuns(道长) | HTTP_502 | HTTP | HTTP 502 |
| kdapi酷豆(切) | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| kkzyKK写真资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| kkzyKK写真资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| mgzyz1芒果资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| mgzyz1芒果资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| mgzyz1芒果资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| xiuseapi秀色 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔃555影视(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃007影视(道长) | HTTP_502 | HTTP | HTTP 502 |
| 快播资源网站┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 51smt4水蜜桃 | HTTP_502 | HTTP | HTTP 502 |
| apittzy探探 | HTML | CONTENT | - |
| hghhh皇冠资源 | HTML | CONTENT | - |
| kdapi酷豆资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| putaozy葡萄 | HTTP_502 | HTTP | HTTP 502 |
| putaozy葡萄 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| ykapi影库资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| ykapi影库资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| ykapi影库资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔃瓜皮TV(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃影视工厂(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃在线之家(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃人人影视(道长) | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| ⚽🏀体育赛事全能王 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 华为吧资源┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 小猫咪资源┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 金马资源网┃采集 | TIMEOUT | TCP | 连接超时：_ssl.c:993: The handshake operation timed out |
| 黑木耳点播┃采集 | HTML | CONTENT | - |
| 888dav抖阴 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 99zy99资源 | HTTP_502 | HTTP | HTTP 502 |
| 99zy99资源 | HTTP_502 | HTTP | HTTP 502 |
| 👒┃小胡┃资源┃ | CONNECTION_ERROR | NET | 其它网络错误：'ascii' codec can't encode characters in position 13-14: ordinal not in range(128) |
| 🔃莫扎兔(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃鸭奈飞(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃看视界(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃101(道长) | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔃兔小贝(道长) | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔃库马伊(道长) | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 523 \| 采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 飘零资源┃采集 | HTTP_403 | HTTP | HTTP 403 |
| 旺旺短剧┃采集 | HTML | CONTENT | - |
| 卧龙点播┃采集 | HTML | CONTENT | - |
| 魔爪资源┃采集 | HTML | CONTENT | - |
| 旺旺资源┃采集 | HTML | CONTENT | - |
| 七七影视┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 蜂巢片库┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 三九影視┃采集 | HTTP_523 | HTTP | HTTP 523 |
| 四九资源┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 奇虎资源┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 快云资源┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 快车资源┃采集 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| 每天资源┃采集 | HTTP_404 | HTTP | HTTP 404 |
| 熊掌资源┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 种子短剧┃采集 | HTML | CONTENT | - |
| 飘花影院┃采集 | HTTP_404 | HTTP | HTTP 404 |
| 飞速资源┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| kdapi酷豆 | HTTP_502 | HTTP | HTTP 502 |
| kdapi酷豆 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🦁┃四九┃资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🛰️飞速┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| ⛱┃可可┃采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔥┃小胡┃4K | HTTP_502 | HTTP | HTTP 502 |
| 🧡┃初恋┃官源 | EMPTY | CONTENT | - |
| 🔃万能(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃喵喵(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃夜空(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃干饭(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃蓝光(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃蓝莓(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃养端(道长) | HTTP_502 | HTTP | HTTP 502 |
| 🔃菜狗(道长) | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔃吸瓜(道长) | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 四圈 \| 采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 茅台 \| 采集 | TLS_ERROR | TLS | TLS 握手失败（[SSL: TLSV1_ALERT_INTERNAL_ERROR] tlsv1 alert internal error）：[SSL: TLSV1_ALERT_INTERNAL_ERROR] tlsv1 alert internal error (_ssl.c:1010) |
| 黑木耳┃采集 | HTML | CONTENT | - |
| 海外看┃采集 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| 🎶明星┃MV | HTML | CONTENT | - |
| 💞色猫资源💞 | HTTP_523 | HTTP | HTTP 523 |
| 🐞vip影院 | HTTP_502 | HTTP | HTTP 502 |
| 🦄性细胞｜🔞 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🐌多多采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔃玩偶姐姐 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 多多资源2 | CONN_ABORTED | TCP | 连接被本机/对端中止：[WinError 10053] 你的主机中的软件中止了一个已建立的连接。 |
| 雨哥哥影视 | HTTP_502 | HTTP | HTTP 502 |
| 醉璃笙TV | HTTP_502 | HTTP | HTTP 502 |
| 🐞玩偶姐姐 | HTTP_502 | HTTP | HTTP 502 |
| 🔮看看资源 | HTML | CONTENT | - |
| 🔮一帆资源 | HTTP_502 | HTTP | HTTP 502 |
| 🔮789盘 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔮奇粹影视 | HTML | CONTENT | - |
| 🔮XYUI | HTTP_502 | HTTP | HTTP 502 |
| 🔮考拉TV | HTTP_302 | HTTP | HTTP 302 |
| 🔮段友影视 | HTML | CONTENT | - |
| 🔮51看剧 | HTML | CONTENT | - |
| 🔮一拳动漫 | HTTP_502 | HTTP | HTTP 502 |
| 🔮畅视影视 | HTTP_502 | HTTP | HTTP 502 |
| 🔮乐活影视 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'lehootv.com |
| 🌀鸣人采集 | HTML | CONTENT | - |
| 🌀木耳采集 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| 🌀喵趣采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🌀映迷快播 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🌀易看快播 | HTTP_502 | HTTP | HTTP 502 |
| 🌀影猫快播 | HTTP_502 | HTTP | HTTP 502 |
| 🌀何以快播 | CONN_ABORTED | TCP | 连接被本机/对端中止：[WinError 10053] 你的主机中的软件中止了一个已建立的连接。 |
| 🌀九零采集 | HTTP_403 | HTTP | HTTP 403 |
| 🌀努努采集 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| 🌀星星采集 | HTTP_404 | HTTP | HTTP 404 |
| 🌀农民采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🌀追风采集 | HTML | CONTENT | - |
| 🌀五一采集 | HTML | CONTENT | - |
| 🌀看剧采集 | HTTP_404 | HTTP | HTTP 404 |
| 🌀一舟采集 | HTTP_502 | HTTP | HTTP 502 |
| 🌀无忧采集 | HTTP_403 | HTTP | HTTP 403 |
| 🌀柠檬采集 | HTML | CONTENT | - |
| 🌀三八采集 | HTTP_403 | HTTP | HTTP 403 |
| 🌀飞速采集 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🌀墨白快播 | HTML | CONTENT | - |
| 🌀风启快播 | CONN_ABORTED | TCP | 连接被本机/对端中止：[WinError 10053] 你的主机中的软件中止了一个已建立的连接。 |
| 🌀剧狗快播 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 蚂蚁｜采集 | HTTP_502 | HTTP | HTTP 502 |
| 快看┃资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔃小强迷 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔷小草1 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 视频分享 | HTTP_502 | HTTP | HTTP 502 |
| 诺讯资源 | EMPTY | CONTENT | - |
| 天堂资源 | HTTP_403 | HTTP | HTTP 403 |
| TV采集 | EMPTY | CONTENT | - |
| 海外电影 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 蓝天资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 韩剧资源 | HTTP_503 | HTTP | HTTP 503 |
| 爱酷影视 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate (_ssl.c:1010) |
| 龙腾资源 | HTTP_502 | HTTP | HTTP 502 |
| 土剧TV | HTTP_404 | HTTP | HTTP 404 |
| 西柚影视 | HTTP_502 | HTTP | HTTP 502 |
| 创艺影视 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 香瓜影视 | HTTP_502 | HTTP | HTTP 502 |
| MX影院 | HTTP_502 | HTTP | HTTP 502 |
| 铭轩影视 | HTTP_502 | HTTP | HTTP 502 |
| 海玉影视 | HTTP_404 | HTTP | HTTP 404 |
| 百淘影视 | HTTP_502 | HTTP | HTTP 502 |
| 天星影视 | HTTP_502 | HTTP | HTTP 502 |
| 胖猫影视 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🐞剧白白 | HTTP_502 | HTTP | HTTP 502 |
| 🔮旋风云 | HTTP_502 | HTTP | HTTP 502 |
| 🔮奈飞云 | HTTP_502 | HTTP | HTTP 502 |
| 🔮影世界 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 🔮天天看 | HTML | CONTENT | - |
| ikun | CONN_REFUSED | TCP | 端口拒绝连接：[WinError 10061] 由于目标计算机积极拒绝，无法连接。 |
| 🚀8天 | UNKNOWN | CONTENT | - |
| 🚀优异 | HTML | CONTENT | - |
| 🚀橘猫 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 电视家 | HTML | CONTENT | - |
| 🔮映迷 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| 官采 | EMPTY | CONTENT | - |
| 影图 | HTTP_526 | HTTP | HTTP 526 |
| 猫咪 | HTTP_404 | HTTP | HTTP 404 |
| 暴風 | CONN_REFUSED | TCP | 端口拒绝连接：[WinError 10061] 由于目标计算机积极拒绝，无法连接。 |
| 索尼 | CONN_REFUSED | TCP | 端口拒绝连接：[WinError 10061] 由于目标计算机积极拒绝，无法连接。 |
| 量子 | CONN_REFUSED | TCP | 端口拒绝连接：[WinError 10061] 由于目标计算机积极拒绝，无法连接。 |
| 非凡 | CONN_REFUSED | TCP | 端口拒绝连接：[WinError 10061] 由于目标计算机积极拒绝，无法连接。 |
| 快帆 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 乐视 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |

## 与上一轮相比

新增可用 **1** 个；本轮失效 **0** 个（相对上轮验活版）。

### 新增可用

- 创享 | 采集  https://ys.cxkjg.cn/api/provide/vod/

### 本轮失效

- 无
