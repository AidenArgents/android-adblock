# Android AdBlock

当前版本：V1.1。针对红果短剧的 Clash 完整配置，23 条广告域名规则，其余请求直连。用户已反馈红果广告拦截有效，不代表所有广告均可屏蔽。

## 订阅

- GitHub Raw: https://raw.githubusercontent.com/AidenArgents/android-adblock/main/HongGuo-AdBlock.yaml
- jsDelivr: https://cdn.jsdelivr.net/gh/AidenArgents/android-adblock@main/HongGuo-AdBlock.yaml

Clash for Android → Profiles → + → URL，粘贴地址并保存，使用 Rule 模式。无需机场节点。国内访问订阅地址的稳定性尚未验证。

## 注意

占位代理不可用，请勿使用 Global 模式。配置采用 fake-ip 和阿里、腾讯 DNS。共享广告域名可能影响其他 App、广告奖励或解锁功能。可通过应用访问控制限制过滤范围。与其他 Android VPN 通常不能同时运行。

## 版本

- V1.1：保留原始有效配置，修复空代理列表兼容性问题。历史文件位于 versions/。

## 来源

规则来源见原配置注释：https://github.com/abclq/home-dns-adblock 。原项目许可及署名以其仓库为准。
