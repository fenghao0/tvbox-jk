# TVBox 配置地址（自动生成）

生成时间：2026-11-30 23:41 (UTC+8)　上游数据更新：2026-11-30 01:30 UTC

> **口径说明**：这里的「可用」指**从本机网络出口**能否取到数据，
> 不代表源站在全球范围内是否可用。换网络环境数字会明显变化。

源数量：去重后共 **123** 个，本轮实测通过 **59** 个，兜底保留 **0** 个，不可用 **64** 个。验活版合计 **59** 个（**48.0%**）。

失败分层：`TLS` 48　`CONTENT` 8　`HTTP` 5　`TCP` 3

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

## 本轮实测可用源（59）

| # | 名称 | API | 响应 | 分类 | 条目 | 历史可用率 |
|---|---|---|---|---|---|---|
| 1 | www.heiliaozyapi.com | `https://www.heiliaozyapi.com/api.php/provide/vod` | 2359ms | 24 | 50 | 100% |
| 2 | AV-91麻豆 | `https://91md.me/api.php/provide/vod` | 4344ms | 20 | 30 | 57% |
| 3 | 猫眼资源 | `https://api.maoyanapi.top/api.php/provide/vod` | 1468ms | 53 | 30 | 100% |
| 4 | AV-精品资源 | `https://www.jingpinx.com/api.php/provide/vod` | 9467ms | 29 | 20 | 14% |
| 5 | 非凡资源·api | `https://api.ffzyapi.com/api.php/provide/vod` | 1672ms | 31 | 20 | 29% |
| 6 | AV-JKUN资源 | `https://jkunzyapi.com/api.php/provide/vod` | 1859ms | 25 | 20 | 29% |
| 7 | AV-乐播资源 | `https://lbapi9.com/api.php/provide/vod` | 7562ms | 17 | 20 | 29% |
| 8 | AV-155资源 | `https://155api.com/api.php/provide/vod` | 4672ms | 24 | 20 | 43% |
| 9 | beiyong.slapibf.com | `https://beiyong.slapibf.com/api.php/provide/vod` | 2438ms | 42 | 20 | 57% |
| 10 | 百度资源 | `https://api.apibdzy.com/api.php/provide/vod` | 3250ms | 54 | 20 | 71% |
| 11 | AV-辣椒资源 | `https://apilj.com/api.php/provide/vod` | 1875ms | 30 | 20 | 71% |
| 12 | 性吧资源 | `https://xingba111.com/api.php/provide/vod` | 4532ms | 42 | 20 | 71% |
| 13 | 非凡资源·cj | `https://cj.ffzyapi.com/api.php/provide/vod` | 2000ms | 31 | 20 | 86% |
| 14 | 暴风资源 | `https://bfzyapi.com/api.php/provide/vod` | 2718ms | 49 | 20 | 100% |
| 15 | 红牛资源·hongniuzy2 | `https://www.hongniuzy2.com/api.php/provide/vod` | 2640ms | 44 | 20 | 100% |
| 16 | 量子资源 | `https://cj.lziapi.com/api.php/provide/vod` | 3250ms | 40 | 20 | 100% |
| 17 | iKun资源 | `https://ikunzyapi.com/api.php/provide/vod` | 3062ms | 53 | 20 | 100% |
| 18 | 樱花资源 | `https://m3u8.apiyhzy.com/api.php/provide/vod` | 4187ms | 33 | 20 | 100% |
| 19 | 电影天堂 | `http://caiji.dyttzyapi.com/api.php/provide/vod` | 2608ms | 32 | 20 | 100% |
| 20 | 魔都资源 | `https://www.mdzyapi.com/api.php/provide/vod` | 1609ms | 42 | 20 | 100% |
| 21 | 最大点播 | `https://zuidazy.me/api.php/provide/vod` | 1937ms | 59 | 20 | 100% |
| 22 | 360资源 | `https://360zy.com/api.php/provide/vod` | 1750ms | 51 | 20 | 100% |
| 23 | 光速资源 | `https://api.guangsuapi.com/api.php/provide/vod` | 3327ms | 44 | 20 | 100% |
| 24 | 极速资源 | `https://jszyapi.com/api.php/provide/vod` | 1000ms | 48 | 20 | 100% |
| 25 | 茅台资源 | `https://caiji.maotaizy.cc/api.php/provide/vod` | 3484ms | 54 | 20 | 100% |
| 26 | 虎牙资源 | `https://www.huyaapi.com/api.php/provide/vod` | 1265ms | 44 | 20 | 100% |
| 27 | 豪华资源 | `https://hhzyapi.com/api.php/provide/vod` | 1655ms | 48 | 20 | 100% |
| 28 | 速博资源 | `https://subocaiji.com/api.php/provide/vod` | 1047ms | 44 | 20 | 100% |
| 29 | 魔都动漫 | `https://caiji.moduapi.cc/api.php/provide/vod` | 2484ms | 42 | 20 | 100% |
| 30 | 无尽资源·api | `https://api.wujinapi.com/api.php/provide/vod` | 1797ms | 63 | 20 | 100% |
| 31 | 无尽资源·api | `https://api.wujinapi.me/api.php/provide/vod` | 2484ms | 63 | 20 | 100% |
| 32 | 最大资源 | `https://api.zuidapi.com/api.php/provide/vod` | 4266ms | 59 | 20 | 100% |
| 33 | 索尼资源 | `https://suoniapi.com/api.php/provide/vod` | 2563ms | 61 | 20 | 100% |
| 34 | 闪电资源 | `https://sdzyapi.com/api.php/provide/vod` | 2125ms | 59 | 20 | 100% |
| 35 | U酷资源 | `https://api.ukuapi.com/api.php/provide/vod` | 5062ms | 29 | 20 | 100% |
| 36 | U酷资源88 | `https://api.ukuapi88.com/api.php/provide/vod` | 1640ms | 29 | 20 | 100% |
| 37 | 如意资源 | `https://cj.rycjapi.com/api.php/provide/vod` | 2625ms | 39 | 20 | 100% |
| 38 | 金鹰点播 | `https://jinyingzy.com/api.php/provide/vod` | 1530ms | 44 | 20 | 100% |
| 39 | 金鹰资源 | `https://jyzyapi.com/api.php/provide/vod` | 1296ms | 44 | 20 | 100% |
| 40 | AV-番号资源 | `http://fhapi9.com/api.php/provide/vod` | 1842ms | 32 | 20 | 100% |
| 41 | AV-鲨鱼资源 | `https://shayuapi.com/api.php/provide/vod` | 1344ms | 22 | 20 | 100% |
| 42 | CK资源 | `https://ckzy.me/api.php/provide/vod` | 1032ms | 2 | 20 | 100% |
| 43 | 红牛资源·hongniuzy3 | `https://www.hongniuzy3.com/api.php/provide/vod` | 1500ms | 44 | 20 | 100% |
| 44 | 牛牛点播 | `https://api.niuniuzy.me/api.php/provide/vod` | 2155ms | 59 | 20 | 100% |
| 45 | 索尼-闪电资源 | `https://xsd.sdzyapi.com/api.php/provide/vod` | 2000ms | 59 | 20 | 100% |
| 46 | 天涯影视 | `https://tyyszyapi.com/api.php/provide/vod` | 1718ms | 39 | 20 | 100% |
| 47 | 天涯资源 | `https://tyyszy.com/api.php/provide/vod` | 1297ms | 39 | 20 | 100% |
| 48 | api.ddapi.cc | `https://api.ddapi.cc/api.php/provide/vod` | 1843ms | 28 | 20 | 100% |
| 49 | apidanaizi.com | `https://apidanaizi.com/api.php/provide/vod` | 3062ms | 36 | 20 | 100% |
| 50 | wujinapi无尽 | `https://api.wujinapi.cc/api.php/provide/vod` | 1077ms | 63 | 20 | 100% |
| 51 | 大地资源网络 | `https://dadiapi.com/api.php/provide/vod` | 2077ms | 29 | 20 | 100% |
| 52 | 无尽资源·api | `https://api.wujinapi.net/api.php/provide/vod` | 1202ms | 63 | 20 | 100% |
| 53 | 360zyzz.com | `https://360zyzz.com/api.php/provide/vod` | 1297ms | 51 | 20 | 100% |
| 54 | api.1080zyku.com | `http://api.1080zyku.com/inc/api.php/provide/vod` | 1469ms | 62 | 20 | 100% |
| 55 | cj.lzcaiji.com | `https://cj.lzcaiji.com/api.php/provide/vod` | 2890ms | 40 | 20 | 100% |
| 56 | subocj.com | `https://subocj.com/api.php/provide/vod` | 1140ms | 44 | 20 | 100% |
| 57 | api.douapi.cc | `https://api.douapi.cc/api.php/provide/vod` | 1641ms | 28 | 20 | 100% |
| 58 | caiji.kuaichezy.org | `https://caiji.kuaichezy.org/api.php/provide/vod` | 1390ms | 59 | 20 | 100% |
| 59 | lovedan.net | `https://lovedan.net/api.php/provide/vod` | 1670ms | 70 | 20 | 100% |

## 建议剔除（53）：连续失败 ≥3 次且历史可用率 <30%

- **飘零资源**（连续失败 7 次，历史可用率 0%，HTTP_403） `https://p2100.net/api.php/provide/vod`
- **卧龙资源·wolongzyw**（连续失败 7 次，历史可用率 0%，HTML） `https://wolongzyw.com/api.php/provide/vod`
- **旺旺短剧**（连续失败 7 次，历史可用率 0%，HTML） `https://wwzy.tv/api.php/provide/vod`
- **卧龙点播**（连续失败 7 次，历史可用率 0%，HTML） `https://collect.wolongzyw.com/api.php/provide/vod`
- **魔爪资源**（连续失败 7 次，历史可用率 0%，HTML） `https://mozhuazy.com/api.php/provide/vod`
- **AV-AIvin**（连续失败 7 次，历史可用率 0%，HTTP_502） `http://lbapiby.com/api.php/provide/vod`
- **AV-玉兔资源**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://apiyutu.com/api.php/provide/vod`
- **AV-老色逼资源**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://apilsbzy1.com/api.php/provide/vod`
- **细胞采集黄色**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://www.xxibaozyw.com/api.php/provide/vod`
- **旺旺资源**（连续失败 7 次，历史可用率 0%，HTML） `https://api.wwzy.tv/api.php/provide/vod`
- **豆瓣资源·caiji**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://caiji.dbzy.tv/api.php/provide/vod`
- **豆瓣资源·dbzy**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://dbzy.tv/api.php/provide/vod`
- **AV-百万资源**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://api.bwzyz.com/api.php/provide/vod`
- **AV-色嗨国**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://api.sexnguon.com/api.php/provide/vod`
- **caiji.dbzy5.com**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://caiji.dbzy5.com/api.php/provide/vod`
- **zy.jinchancaiji.com**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://zy.jinchancaiji.com/api.php/provide/vod`
- **七七影视**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://www.qiqidys.com/api.php/provide/vod`
- **华为吧资源**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://huawei8.live/api.php/provide/vod`
- **卧龙资源·collect**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://collect.wolongzy.cc/api.php/provide/vod`
- **小猫咪资源**（连续失败 7 次，历史可用率 0%，TLS_EOF） `https://zy.xmm.hk/api.php/provide/vod`

## 本轮未通过验活（64）

| 源 | 结果 | 层级 | 原因 |
|---|---|---|---|
| 飘零资源 | HTTP_403 | HTTP | HTTP 403 |
| 卧龙资源·wolongzyw | HTML | CONTENT | - |
| 旺旺短剧 | HTML | CONTENT | - |
| 丫丫资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 卧龙点播 | HTML | CONTENT | - |
| 爱奇艺 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 魔爪资源 | HTML | CONTENT | - |
| AV-AIvin | HTTP_502 | HTTP | HTTP 502 |
| AV-奥斯卡资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| AV-奶香香 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| AV-玉兔资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| AV-老色逼资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 细胞采集黄色 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 旺旺资源 | HTML | CONTENT | - |
| 豆瓣资源·caiji | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 豆瓣资源·dbzy | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| AV-souav资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| AV-森林资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| AV-百万资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| AV-色嗨国 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 黄色资源啊啊 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate (_ssl.c:1010) |
| caiji.dbzy5.com | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| zy.jinchancaiji.com | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 七七影视 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 华为吧资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 卧龙资源·collect | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 小猫咪资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 快播资源网站 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 蜂巢片库 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 金马资源网 | TIMEOUT | TCP | 连接超时：_ssl.c:993: The handshake operation timed out |
| 黑木耳 | HTML | CONTENT | - |
| 黑木耳点播 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| xingba222.com | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| a.uezy.pw | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| fqzy4.me | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| to.to-long.com | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| vs.okcdn100.top | HTTP_404 | HTTP | HTTP 404 |
| www.fantuan.tv | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| www.heimuer.tv | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| www.yyzywcj.com | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| zy.sh0o.cn | CONN_ABORTED | TCP | 连接被本机/对端中止：[WinError 10053] 你的主机中的软件中止了一个已建立的连接。 |
| 三九影視 | HTTP_523 | HTTP | HTTP 523 |
| 四九资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 奇虎资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 快云资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 快车资源 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| 每天资源 | HTTP_404 | HTTP | HTTP 404 |
| 海外看 | TLS_CERT | TLS | 证书错误（过期或主机名不匹配）：[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1010) |
| 熊掌资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 种子短剧 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 飘花影院 | TIMEOUT | TCP | 超时（25s） |
| 飞速资源 | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 91av.cyou | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| 91jpzyw.com | HTML | CONTENT | - |
| api.souavzyw.net | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| bhziyuan.com | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| hsckzy.xyz | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| siwazyw.tv | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| thzy1.me | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| vnzyz.com | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| www.avre06.com | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| www.xiangjiaozyw.com | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |
| xxavs.com | UNKNOWN | CONTENT | - |
| xzybb2.com | TLS_EOF | TLS | TLS 连接被中断（对端提前关闭，常见于反爬/GFW）：[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010) |

## 与上一轮相比

新增可用 **3** 个；本轮失效 **3** 个（相对上轮验活版）。

### 新增可用

- AV-155资源  https://155api.com/api.php/provide/vod
- AV-91麻豆  https://91md.me/api.php/provide/vod
- AV-精品资源  https://www.jingpinx.com/api.php/provide/vod

### 本轮失效

- 爱奇艺  https://iqiyizyapi.com/api.php/provide/vod
- AV-奥斯卡资源  https://aosikazy.com/api.php/provide/vod
- 黄色资源啊啊  https://hsckzy888.com/api.php/provide/vod
