# 首页排版与视觉参考

本次参考日期为 **2026-10-13**。Star 数是 GitHub 官方 API 的当日观察，数字会变化；关注度不能证明某种排版带来增长。

| 官方项目 | 当日观察 | 借鉴的结构 |
|---|---:|---|
| [Uptime Kuma](https://github.com/louislam/uptime-kuma) | 92,405 Stars | 简短定位、状态徽章、视觉预览，随后给最短上手入口 |
| [Netdata](https://github.com/netdata/netdata) | 80,922 Stars | 首屏短导航，把长篇内容分层，引导到上手、文档、社区和贡献 |
| [AdGuard Home](https://github.com/AdguardTeam/AdGuardHome) | 37,393 Stars | 清楚的用途、预览、快速开始与已知限制，完整的贡献和隐私入口 |

数值来源：[Uptime Kuma API](https://api.github.com/repos/louislam/uptime-kuma)、[Netdata API](https://api.github.com/repos/netdata/netdata)、[AdGuard Home API](https://api.github.com/repos/AdguardTeam/AdGuardHome)。

## 2026 年 10 月的首页设计

首页顺序为：原创诊断路径横幅 → 中英文与短导航 → 真实离线 CI / MIT / Python 徽章 → 三种症状 → 离线示例与 dry-run → 调查路径 → 简短最新状态 → 工具与反馈。完整测量成绩继续保存在最新进度页。

图形使用深绿背景、浅色文字和浅绿强调，展示接入、路由器、代理/TCP、目标服务的流程示意。它不是实时仪表盘，不显示虚构的在线设备、带宽或通过率。原始真实数据、失败、长尾及直播待验收状态仍由文档与机器可读摘要承载。

旧版横幅与分享图已归档到 Git 历史。当前的[中文横幅](../../assets/banner.png)和[英文横幅](../../assets/banner-en.png)使用 1400 × 440 的 PNG，[分享封面](../../assets/social-preview.png)为 1280 × 640。

已知限制保持在首页可见：US 原间歇超时没有被后续成功覆盖，AU 多组共享出口，完整文件测试不能代替手机持续直播验收。保留能够帮助访客判断使用范围的信息。

## 新手入口调整 · 2026-10-21

首页改为用途与三类症状 → 默认离线报告 → 显式轻量实测 → 结果解释 → 进阶/案例导航。详细 AU / US 数据不再堆在首页，原报告与 JSON 继续由 `docs/archive/README.md`、最新进度及 Agent 提示词索引。原 15 分钟准备指南保存在 `docs/runbooks/advanced-start.md`，快启页改为选择入口。

新入口提供合成结果、逐项预算和白名单报告，优先让首次使用者理解失败分母与下一步；没有承诺一次小检查即可定位全部网络层或修复直播卡顿。此次没有复制外部项目资产，也没有将页面改版视为访问量增长证据。
