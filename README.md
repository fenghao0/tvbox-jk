# vbox-jk　影视壳源跟踪

[fenghao0/tvbox](https://github.com/fenghao0/tvbox) 源清单的**验活跟踪**仓库。

每天 4 次在本机（DSH 定时任务）拉取上游源清单 → 逐源验活 → 把结果推到本仓库。

## 产物

| 文件 | 说明 |
|---|---|
| `config/tvbox-ok.json` | **验活版**，只含本轮通过验活的源，可直接填影视壳「配置地址」 |
| `config/tvbox-all.json` | 全量版，含未通过验活的源 |
| `config/status.json` | 机器可读跟踪快照：每源的历史可用率、连续失败次数、上次可用时间 |
| `LINKS.md` | 人读报告：本轮可用源表、失败原因、与上轮对比、复核建议 |

## 接口地址

```
https://cdn.jsdelivr.net/gh/fenghao0/vbox-jk@main/config/tvbox-ok.json
```

备用直链（GitHub raw）：

```
https://raw.githubusercontent.com/fenghao0/vbox-jk/main/config/tvbox-ok.json
```

> jsDelivr 对 `@main` 有缓存，更新后可能延迟生效；急用可加 `?t=时间戳`。

## 验活口径

请求 `接口地址?ac=list`，返回内容能解析出：

- CMS JSON（含 `list` 或 `class` 字段），或
- CMS XML（含 `list` 节点）

才算通过。以下一律判为不可用：网络超时、连接失败、HTTP 非 200、HTML 页面（含 Cloudflare 类挑战页）、空响应、非法 XML。

## 请求量控制

- 同一 API 只测一次（大小写、尾斜杠归一化后去重）
- **同域名串行**：同一源站同一时刻只有 1 个请求
- 同域名请求间隔 0.5~1.0s 抖动
- 超时 10s，失败只重试 1 次，响应超过 8MB 放弃

实测全量 123 源一轮约 **65 秒**。

## 保活机制

- 上游同步走 3 个通道（GitHub raw → jsDelivr → gh-proxy），全挂时沿用上一份 `cmstv.json`
- 上轮可用、本轮仅超时/连不上的源，**保留在验活版**里，避免一次网络抖动就掉源
- `status.json` 记录真实结果（兜底源在 `ok` 字段仍为 `false`，另见 `last_ok`）

## 运行

```bash
python scripts/sync_upstream.py     # 1) 同步上游源清单
python scripts/probe_sources.py     # 2) 验活并生成产物
```

`data/seed.json` 是首次部署用的种子清单（上游全挂时的初始数据）。

## 免责

源均为第三方影视采集站，内容版权归原站，仅供个人技术研究与自用，请勿分发或商用。
上游清单中包含标注 `adult: true` 的源，本项目**不额外过滤**，与上游保持一致。
