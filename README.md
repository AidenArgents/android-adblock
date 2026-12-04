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

**V1.4：小游戏推广与营销拦截增强版（待实测）。**

保留27条原规则及嗅探，新增9条候选规则，共36条。参考 https://github.com/nethao/openwrt-shortdrama-adblock 。可能影响小游戏、短链接、下载更新、电商及奖励功能。未确认截图广告的真实来源。

保留27条域名规则，启用 HTTP、TLS、QUIC 嗅探及纯 IP 嗅探，不主动覆盖原目标地址。推荐 Clash Meta for Android；旧内核可能不支持嗅探。尚未手机实测，不保证识别所有广告。

在 V1.1 的23条规则基础上，新增4条从两个 APK 静态代码中发现的广告相关域名：`ad.zijieapi.com`、`ads.zijieapi.com`、`ads3-normal.zijieapi.com`、`ads5-normal.zijieapi.com`。

重要说明：APK 静态分析只能证明域名字符串或相关代码存在，不能证明这些域名一定用于当前广告投放，也不能证明拦截后两款 App 的所有功能均正常。新增规则及双 App 效果仍需用户实际测试。静态分析不能证明拼多多推广广告具体由哪个域名投放。

## 使用方法

Clash for Android → Profiles → + → URL，粘贴上面的 Fastly 主地址（或 Gcore 备用地址）并保存，使用 Rule 模式。无需机场节点。国内 CDN 可用性可能因运营商和网络环境变化。

## 注意

配置中的占位代理不可用，请勿使用 Global 模式。配置采用 fake-ip 和阿里、腾讯 DNS。共享广告域名可能影响其他 App、广告奖励或解锁功能。与其他 Android VPN 通常不能同时运行。

## 版本记录

- V1.1：红果短剧基础版，23条广告域名规则。
- V1.4：当前固定订阅，36条规则，待实测。
- V1.3：历史版本，新增域名嗅探，27条规则不变。
- V1.2：历史版本，红果 + 番茄小说，27条广告域名规则。
- V1.2 Beta 测试文件保留在 `versions/HongGuo-FanQie-AdBlock-V1.2-beta.yaml` 作为历史归档；当前固定订阅已更新为 V1.4。

## 来源与许可

基础规则来源：https://github.com/abclq/home-dns-adblock 。请遵守原项目许可及署名要求。
