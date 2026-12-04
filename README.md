# Android AdBlock

当前稳定版：V1.1（红果短剧）。V1.2 Beta 增加了从红果短剧、番茄小说 APK 静态分析中发现的广告相关域名，尚未在手机上验证，不应替换稳定订阅。

## 稳定版订阅（V1.1）

- Fastly: https://fastly.jsdelivr.net/gh/AidenArgents/android-adblock@main/HongGuo-AdBlock.yaml
- Gcore: https://gcore.jsdelivr.net/gh/AidenArgents/android-adblock@main/HongGuo-AdBlock.yaml

## 测试版（V1.2 Beta：红果 + 番茄）

请先下载或导入测试，确认两款 App 的播放、阅读、登录、搜索及广告情况正常后，再考虑升级稳定版。

- GitHub 文件: https://github.com/AidenArgents/android-adblock/blob/main/versions/HongGuo-FanQie-AdBlock-V1.2-beta.yaml
- Fastly: https://fastly.jsdelivr.net/gh/AidenArgents/android-adblock@main/versions/HongGuo-FanQie-AdBlock-V1.2-beta.yaml
- Gcore: https://gcore.jsdelivr.net/gh/AidenArgents/android-adblock@main/versions/HongGuo-FanQie-AdBlock-V1.2-beta.yaml

V1.2 Beta 新增的四条规则来自 APK 静态代码中出现的广告相关域名，不代表已确认这些域名在实际广告请求中被使用。静态分析不能证明具体拼多多推广广告由哪个域名投放。

## 使用说明

Clash for Android → Profiles → + → URL，粘贴对应订阅地址并保存，使用 Rule 模式。无需机场节点。国内访问 CDN 的稳定性因运营商和网络环境而异。

## 注意

配置中的占位代理不可用，请勿使用 Global 模式。配置采用 fake-ip 和阿里、腾讯 DNS。共享广告域名可能影响其他 App、广告奖励或解锁功能。建议先用测试版验证，发现异常时退回 V1.1。与其他 Android VPN 通常不能同时运行。

## 版本记录

- V1.1：红果短剧稳定版，23 条广告域名规则。用户反馈红果部分广告拦截有效。
- V1.2 Beta：在 V1.1 基础上新增 ad.zijieapi.com、ads.zijieapi.com、ads3-normal.zijieapi.com、ads5-normal.zijieapi.com。依据红果及番茄小说 APK 静态分析提出，尚未设备实测。

## 来源与许可

基础规则来源：https://github.com/abclq/home-dns-adblock 。请遵守原项目许可及署名要求。
