## Repeated-request finding (V3.0)

The production rules for the observed `polaris*` and `ads3-normal-*` ad endpoints already use `REJECT-DROP`. This changes how each matched connection is handled; it does **not** control the app's retry schedule. If the app continues submitting the same hostname every 30–65 seconds, Clash cannot safely stop that app-level timer with another REJECT/DROP rule. Do not add broader DNS overrides solely to reduce connection-log counts.

DNS-Test-B was inconclusive: the supplied logs showed continued domain-based TCP connections and no explicit NXDOMAIN evidence. It is marked experimental/not recommended. Keep using the production `HongGuo-AdBlock.yaml` (INFO logging). Further optimization should focus on identifying whether retries are app-level, DNS-level, or connection-level from timestamped records; avoid changing DNS, sniffing, or normal-service routing without evidence.

## V3.0

Converted 163 existing REJECT rules to REJECT-DROP without changing match scope or order. Production INFO unchanged. DNS-Test-A.yaml uses DEBUG; DNS-Test-B.yaml adds exact-host fake-ip exclusions and rcode://name_error policy for polaris5-normal-lq.zijieapi.com and ads3-normal-hl.zijieapi.com. Experimental client compatibility and efficacy unverified. Compare 10-minute active viewing sessions, DNS and connection retries separately. Production DNS unchanged.

## V2.9

仅将 7 条已有高频拦截规则改为 REJECT-DROP，保持原匹配范围、视频白名单和 INFO 日志。观看与挂机时段分别统计；警告日志单独统计。实际效果待测试。

## 最新版本 V2.8

将 20 条已有高频广告拦截规则从 REJECT 改为 REJECT-DROP，不扩大匹配范围，保留 INFO 日志、视频白名单和固定订阅。按每分钟连接和拦截次数及瞬时峰值验证，实际重试和耗电效果待测试。备份：`versions/HongGuo-AdBlock-V2.7.1.yaml`。

## 长期维护原则

本订阅仅在观看红果短剧、番茄小说视频时使用。激进拦截所有已识别广告，包括拼多多、网商银行、抖音电商、独立站、直播推广及小游戏；允许其他电商功能受影响，保护正常短剧播放。保留 INFO 日志，不通过隐藏日志减少统计量；以单位时间连接次数和重复请求评估优化。保留历史拦截范围与固定订阅地址。

## 最新版本 V2.7

发热优化测试：保留 INFO 日志以统计请求频率，高频重试域名 reading-ad、bytegecko.com、dig.bdurl.net、mon11-misc-hl.fqnovel.com 改为 REJECT-DROP。保留全部拦截范围、嗅探和视频白名单。需内核支持 REJECT-DROP，实际发热及播放效果待验证。V2.6 备份见 `versions/HongGuo-AdBlock-V2.6.yaml`，固定订阅不变。

## 最新版本 V2.6

新增广告下发接口关键词、reading-ad 备用视频 CDN 及落地页拦截，置于 DIRECT 白名单之前；新增四个精确域名测试。保留 V2.5 规则及固定订阅地址，备份 `versions/HongGuo-AdBlock-V2.5.yaml`。实际效果待验证，可能影响其他功能。

## 最新版本 V2.5

拼多多全域名及穿山甲广告域名专项拦截；新增后缀：pinduoduo.com、yangkeduo.com、pddpic.com、pangolin-sdk-toutiao2.com、pangolin-sdk-toutiao-b.com。保留 V2.4 规则，备份 `versions/HongGuo-AdBlock-V2.4.yaml`。固定订阅不变。仅用于红果和番茄视频观看，可能影响购物及其他功能。

## 最新版本 V2.4

新增 `douyinpic.com` 整体拦截，以及 `px.ucweb.com`、`h-adashx.ut.ele.me`、`app-monitor.ele.me` 精确拦截。保留 V2.3 所有拦截规则；`imapi-oth.zijieapi.com` 暂不拦截。图片 CDN 可能误伤正常图片。V2.3 备份见 `versions/HongGuo-AdBlock-V2.3.yaml`。固定订阅地址不变。

# Android AdBlock

## 固定订阅（长期不变）

**只需要导入这一个订阅地址，以后版本更新不需要更换链接：**

- 主地址（Fastly）：https://fastly.jsdelivr.net/gh/AidenArgents/android-adblock@main/HongGuo-AdBlock.yaml
- 备用地址（Gcore）：https://gcore.jsdelivr.net/gh/AidenArgents/android-adblock@main/HongGuo-AdBlock.yaml

两个地址指向同一个固定文件。若主地址不可访问，可改用备用地址；日常只需保存其中一个。

## 更新机制

- Clash 始终订阅仓库根目录的 `HongGuo-AdBlock.yaml`。
- 每次发布新版本时，直接更新这个文件的内容，**不改变文件路径、订阅 URL 或仓库名**。
- 用户在 Clash 中更新配置即可获取新版，无需重新添加订阅。
- `versions/` 目录仅用于保存历史版本和测试归档，不作为日常订阅地址。

## 当前版本

**V2.3：激进拦截测试版。** 在 V2.2 基础上新增拦截：`adim.pinduoduo.com`、`o2oad.elemecdn.com`、`g.cn.miaozhen.com`、`mon3-misc-hl.fqnovel.com`，并将 `bytegecko.com` 整个域名后缀从 DIRECT 改为 REJECT。此举可能影响字节动态资源、图片或页面组件；如出现异常可回退 V2.2。V2.2 已归档至 `versions/HongGuo-AdBlock-V2.2.yaml`。其余 `douyinpic.com`、`amemv.com`、`snssdk.com`、`zijieapi.com`、`byteimg.com` 未整体封锁，避免大范围误伤。

## 使用方法

Clash for Android → Profiles → + → URL，粘贴上面的 Fastly 主地址（或 Gcore 备用地址）并保存，使用 Rule 模式。无需机场节点。国内 CDN 可用性可能因运营商和网络环境变化。

## 注意

配置中的占位代理不可用，请勿使用 Global 模式。配置采用 fake-ip 和阿里、腾讯 DNS。共享广告域名可能影响其他 App、广告奖励或解锁功能。与其他 Android VPN 通常不能同时运行。

## 版本记录

- V1.1：红果短剧基础版，23条广告域名规则。
- V2.2：当前固定订阅，增加两条精确直播候选域名规则。
- V2.1：历史版本，测试封锁 `douyincdn.com` 与 `douyinliving.com`。
- V1.4：历史版本，36条规则，待实测。
- V1.3：历史版本，新增域名嗅探，27条规则不变。
- V1.2：历史版本，红果 + 番茄小说，27条广告域名规则。
- V1.2 Beta 测试文件保留在 `versions/HongGuo-FanQie-AdBlock-V1.2-beta.yaml` 作为历史归档；当前固定订阅已更新为 V2.2。

## 来源与许可

基础规则来源：https://github.com/abclq/home-dns-adblock 。请遵守原项目许可及署名要求。


DNS Test B correction: its exact-host DNS policy and fake-ip-filter now target `ads3-normal-lq.zijieapi.com`, matching the host actually observed in the user's logs. The previous `ads3-normal-hl` target was a mismatch. This remains an experimental test; NXDOMAIN effectiveness must be verified on-device.
