# V4.0 上游规则差异报告

只同步字节系广告专项域名。自动新增必须命中窄范围广告特征；不自动增加通用图片、配置、安全、传输或其他平台域名。

## 上游范围内域名统计

| 来源 | 范围内域名数 |
|---|---:|
| [home](https://raw.githubusercontent.com/abclq/home-dns-adblock/main/dist/adguard-dns.txt) | 48 |
| [awa](https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/AWAvenue-Ads-Rule.txt) | 46 |
| [cats](https://raw.githubusercontent.com/Cats-Team/AdRules/main/adrules_domainset.txt) | 77 |
| [proxy](https://raw.githubusercontent.com/GooseAIAgent/ProxyRule/main/QuantumultX/hongguo-ads/hongguo-ads.list) | 26 |

去重后 142 个域名；已拦截 71 个；自动新增 5 个；待审核 66 个。

## 自动新增（精确域名）

| 域名 | 来源 |
|---|---|
| `api-access.pangolin-sdk-toutiao3.com` | awa, cats |
| `api-access.pangolin-sdk-toutiao4.com` | awa, cats |
| `api-access.pangolin-sdk-toutiao5.com` | awa, cats |
| `dsp.toutiao.com` | cats |
| `pangolin.snssdk.com` | cats |

## 待审核（不自动生效）

| 域名 | 来源 |
|---|---|
| `abtest-ch.snssdk.com` | awa, cats |
| `applog.snssdk.com` | cats |
| `applog.zijieapi.com` | awa, cats |
| `bds.snssdk.com` | cats |
| `d.toutiao.com` | cats |
| `dm-hl.toutiao.com` | cats |
| `dm.bytedance.com` | cats |
| `dm.pstatp.com` | cats |
| `dm.toutiao.com` | awa, cats |
| `effect.snssdk.com` | proxy |
| `extlog.snssdk.com` | cats |
| `feedback-c.zijieapi.com` | cats |
| `frontier100-toutiao-lf.fqnovel.com` | cats |
| `gecko.snssdk.com` | cats |
| `i-lq-snssdk.com` | proxy |
| `i.snssdk.com` | proxy |
| `is.snssdk.com` | proxy |
| `log-hl.snssdk.com` | cats |
| `log.amemv.com` | awa, cats |
| `log.zijieapi.com` | awa, cats |
| `log0-misc-alinc2.amemv.com` | cats |
| `log0-misc-hl.amemv.com` | cats |
| `log0-misc-lf.amemv.com` | cats |
| `log0-misc-lq.amemv.com` | cats |
| `log3-misc-lf.amemv.com` | cats |
| `log3-misc-lq.amemv.com` | cats |
| `log5-misc-lf.amemv.com` | cats |
| `log5-misc-lq.amemv.com` | cats |
| `mcs.snssdk.com` | proxy |
| `mcs.zijieapi.com` | cats |
| `mon.snssdk.com` | cats |
| `mon.zijieapi.com` | cats |
| `monsetting.toutiao.com` | awa, cats |
| `mssdk.bytedance.com` | cats |
| `mssdk.zijieapi.com` | awa, cats |
| `nativeapp.toutiao.com` | cats |
| `open.snssdk.com` | awa, cats |
| `os-mon.zijieapi.com` | cats |
| `p1-feedback.byteimg.com` | cats |
| `p3-tt.byteimg.com` | cats |
| `partner.toutiao.com` | cats |
| `pc-mon.zijieapi.com` | cats |
| `polaris.zijieapi.com` | cats |
| `saveu5-normal-lq.zijieapi.com` | cats |
| `security-lq.snssdk.com` | proxy |
| `sm.toutiao.com` | cats |
| `starkgame.zijieapi.com` | cats |
| `timon.zijieapi.com` | cats |
| `tnc0-aliec2.zijieapi.com` | home |
| `tnc0-alisc1.zijieapi.com` | home |
| `tnc0-bjlgy.zijieapi.com` | awa |
| `tnc3-aliec2.bytedance.com` | awa |
| `tnc3-aliec2.snssdk.com` | awa |
| `tnc3-aliec2.zijieapi.com` | home |
| `tnc3-alisc1.bytedance.com` | awa |
| `tnc3-alisc1.snssdk.com` | awa |
| `tnc3-alisc1.zijieapi.com` | cats, home |
| `tnc3-bjlgy.bytedance.com` | awa |
| `tnc3-bjlgy.snssdk.com` | awa |
| `tnc3-bjlgy.zijieapi.com` | cats |
| `tsearch.snssdk.com` | cats |
| `ug.snssdk.com` | cats |
| `vcl-brain.snssdk.com` | cats |
| `vcs.zijieapi.com` | cats |
| `view.zijieapi.com` | cats |
| `xlog.snssdk.com` | cats |

### 关键词规则

上游关键词仅供审核，不自动导入；例如 flow-imagex-sign 可能是共享图床。
- `ad-sign.byteimg` — proxy
- `flow-imagex-sign.byteimg` — proxy

上游来源及许可：home-dns-adblock (MIT)、AWAvenue (GPL-3.0)、AdRules (生成规则沿用各上游许可)、ProxyRule（仅取公开域名事实作差异审核）。详见各项目原仓库；不复制全量规则库。
