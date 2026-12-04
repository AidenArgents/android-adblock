# Android AdBlock

## 固定订阅（长期不变）

**只需要导入这一个订阅地址，以后版本更新不需要更换链接：**

- 主地址（Fastly）：https://fastly.jsdelivr.net/gh/AidenArgents/android-adblock@main/HongGuo-AdBlock.yaml
- 备用地址（Gcore）：https://gcore.jsdelivr.net/gh/AidenArgents/android-adblock@main/HongGuo-AdBlock.yaml

两个地址指向同一个固定文件。若主地址不可访问，可改用备用地址；日常只需保存其中一个。

## 更新机制

- Clash 始终订阅仓库根目录的 `HongGuo-AdBlock.yaml`。
- 每次发布新稳定版时，直接更新这个文件的内容，**不改变文件路径、订阅 URL 或仓库名**。
- 用户在 Clash 中更新配置即可获取新版，无需重新添加订阅。
- `versions/` 目录仅用于保存历史版本和测试归档，不作为日常订阅地址。

## 当前版本状态

- 稳定订阅：V1.1（红果短剧，23 条域名规则；用户已反馈部分红果广告被拦截）。
- 测试归档：V1.2 Beta（红果 + 番茄）。文件位于 `versions/HongGuo-FanQie-AdBlock-V1.2-beta.yaml`，由 APK 静态分析新增4条广告相关域名，尚未经过手机实测。**不要把这个历史/测试文件当作长期订阅。**

V1.2 Beta 新增的域名来自 APK 静态代码中出现的广告相关域名，不代表已确认这些域名在实际广告请求中被使用。静态分析不能证明具体拼多多推广广告由哪个域名投放。

## 使用方法

Clash for Android → Profiles → + → URL，粘贴上面的 Fastly 主地址（或 Gcore 备用地址）并保存，使用 Rule 模式。无需机场节点。国内 CDN 可用性可能因运营商和网络环境变化。

## 注意

配置中的占位代理不可用，请勿使用 Global 模式。配置采用 fake-ip 和阿里、腾讯 DNS。共享广告域名可能影响其他 App、广告奖励或解锁功能。与其他 Android VPN 通常不能同时运行。

## 版本记录

- V1.1：当前稳定版，23 条广告域名规则。
- V1.2 Beta：测试归档，在 V1.1 基础上新增 `ad.zijieapi.com`、`ads.zijieapi.com`、`ads3-normal.zijieapi.com`、`ads5-normal.zijieapi.com`。尚未设备实测。测试通过后将更新根目录固定订阅文件，而不是更换订阅地址。

## 来源与许可

基础规则来源：https://github.com/abclq/home-dns-adblock 。请遵守原项目许可及署名要求。
