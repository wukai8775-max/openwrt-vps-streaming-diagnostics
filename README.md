![OpenWrt × VPS 直播网络实战体系](assets/banner.png)

[![GitHub stars](https://img.shields.io/github/stars/wukai8775-max/openwrt-vps-streaming-diagnostics?style=social)](https://github.com/wukai8775-max/openwrt-vps-streaming-diagnostics/stargazers) [![Offline verification](https://github.com/wukai8775-max/openwrt-vps-streaming-diagnostics/actions/workflows/ci.yml/badge.svg)](https://github.com/wukai8775-max/openwrt-vps-streaming-diagnostics/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](#第一次运行)

# OpenWrt × VPS 跨境直播网络实战体系：从 0 搭建、并发验收到标准化运维

> Wi-Fi 连上了，直播却卡顿、下载半路断、几台手机一起播就掉线？这里有一套经多国业务实战打磨的方法：零基础三关教材、L0–L4 逐级验收、防断网回滚规范，以及能离线试跑的诊断工具。

**适合这些人**

- 搭建或维护海外、跨境直播网络的运营和技术人员
- 用 OpenWrt / Kwrt 软路由配置 PassWall、Xray 分流的玩家
- 要接手或交接现有线路，需要一份能照着验收的清单

**第一次接手线路？先读[第 0 章 · 大白话原理与名词表](docs/concepts/README.md)。** 用五分钟看懂从手机到直播平台的四项检查，分清手机 VPN、路由器分流和 VPS 各自做什么。

[新手三关](docs/tutorials/README.md) · [按任务查手册](docs/runbooks/README.md) · [English](README.en.md)

## 真实案例里的结果

| 遇到的问题 | 案例记录的结果 |
|---|---|
| 连上 Wi-Fi 马上掉线 | 修复前九个故障组 0/18 次取得 IP；修复后澳洲 15 组 Wi-Fi 全部取得 IP 并走预期出口。[Wi-Fi 修复记录](docs/archive/au-wifi-association-2026-11-11.md) |
| 两路直播同时推能不能稳住 | 美国线路上两路 720p30 推流并发约 20 分钟，每路约 4.19 Mbps，36,000 帧全部送达。测试由一台电脑推给私有接收端，双手机和公开平台仍需另测。[双路推流案例](docs/archive/us-dual-rtmp-2026-11-16.md) |
| 下载能收到数据但总超时 | 结果保留部分下载的超时记录，复测时逐项核对哪些传输完整完成。[下载超时复查](docs/archive/au-group-12-followup-2026-10-21.md) |

每个案例都记录了当时的线路和条件，不能直接当作你的验收结论。[案例库](docs/archive/README.md)

## 三样可以直接拿走的东西

![从左到右依次为 LuCI 脱敏红框图解、离线验收表示例（L2 性能通过，待 L3 真机试播）和六套 AI 启动词速查表](assets/workflow-preview.png)

[看 LuCI 红框图解](docs/tutorials/02-router.md#只让这一台走新节点) · [获取离线 HTML 验收表](tools/vps-checklist.html) · [复制 AI 启动词](docs/ai/README.md)

## 搭建与验收流程

| 按顺序学 | 这一步什么时候算完成 |
|---|---|
| [第 1 关 · 跑通最小闭环](docs/tutorials/01-computer.md) | 一台电脑用新 VPS 打开目标应用，出口符合预期。 |
| [第 2 关 · 上软路由](docs/tutorials/02-router.md) | 只让一台测试设备连独立 Wi-Fi，验证分流。管理页和原网络仍可用。 |
| [第 3 关 · 上业务](docs/tutorials/03-live.md) | 逐组查隔离与并发，普通时段和高峰分别试播，异常能退回。 |

现有线路突然掉线或卡顿，直接看[故障排查](docs/runbooks/vps-workflow.md#已有线路故障)。远程管理电脑留在原网，另用一台设备测试。

## 今天要办哪件事

| 任务 | 先做什么 |
|---|---|
| 让 AI 帮你配置、看图或排障 | [AI 协作专区（分模型提示词）](docs/ai/README.md) · Agent 自动读取 [AGENTS.md](AGENTS.md) |
| [新增 VPS](docs/runbooks/vps-workflow.md#新增-vps) | 用电脑单独测试新服务器，确认出口和目标应用正常。 |
| [原机换 IP](docs/runbooks/vps-workflow.md#原机换-ip) | 在云控制台核对原实例和新地址。旧地址已回收时，先确认备线可用。 |
| [换整台 VPS](docs/runbooks/vps-workflow.md#换整台-vps) | 保留旧线路，用同一设备对比新旧线路，确认能切回旧线或备线。 |
| [已有线路故障](docs/runbooks/vps-workflow.md#已有线路故障) | 先看是单台、整组还是多组异常，记录时间和现象。 |
| [给 RG-X60 PRO 刷 Kwrt](#rg-x60-pro-刷机) | 先按硬件版本核对固件和校验值。 |

准备改动时，先做[变更前检查](docs/runbooks/vps-workflow.md#开始前)，写清受影响的组和回退办法。

```mermaid
flowchart TD
    Add["新增 VPS"] --> Verify["单独验证新节点"]
    IP["原机换 IP"] --> Check["核对实例和新地址"]
    Move["换整台 VPS"] --> Compare["对比新旧线路"]
    Fault["已有线路故障"] --> Locate{"已定位且需要改动？"}
    Verify --> Trial["只让一台设备试用"]
    Check --> Trial
    Compare --> Trial
    Locate -->|是| Trial
    Locate -->|否| Record["记录现象和下一步"]
    Trial --> Test{"连通、负载和实际业务都通过？"}
    Test -->|通过| Expand["逐组迁移，每组复查"]
    Test -->|未测完| Record
    Test -->|异常| Stop["停止扩展，按预案恢复并复查"]
```

[单台试用与验收](docs/runbooks/vps-workflow.md#单台试用与验收)时，管理连接或其他组受影响就停下。未测的组单独标记，交接时写清楚哪些设备实际通过。

**现场交接**　解压仓库后双击[离线检查表](tools/vps-checklist.html)，参照[工具证据模板](docs/runbooks/tool-evidence.md#交接模板)记录实测结果。性能通过到 L2，普通时段真机试播通过到 L3，业务高峰复测通过才到 L4。[完整分级](docs/runbooks/vps-workflow.md#怎样判断验收等级)

## 第一次运行

只想读报告可以直接看[结果示例](docs/runbooks/result-examples.md)。

以下命令在 **macOS 或 Linux 的终端**运行。演示需要 **Python 3.10 或更新版本**，可用 `python3 --version` 检查。

### 1. 用离线示例练习读报告

在 GitHub 点 **Code → Download ZIP**，解压后在终端进入包含 `README.md` 和 `tools/` 的文件夹。已安装 Git 的读者可以运行下面两行，下载并进入仓库。不要把 token 写进命令或仓库地址。

```sh
git clone https://github.com/wukai8775-max/openwrt-vps-streaming-diagnostics.git
cd openwrt-vps-streaming-diagnostics
```

```sh
python3 tools/quick-check.py
```

报告开头会写「离线合成示例」。你会看到 **小请求 3/3 成功**，但 **下载只有 1/2 完整**，另一轮只收到部分数据就超时。这一步只读取项目内的示例数据。[逐项解释](docs/runbooks/result-examples.md)

### 2. 检查自己当前的网络

实际检查另需 **curl 8.4 或更新版本**，可用 `curl --version` 检查。运行第一行查看计划，再运行第二行发起检查。

```sh
python3 tools/quick-check.py --plan
python3 tools/quick-check.py --execute
```

默认通过电脑当前的 IPv4 路由，向一个公开网站顺序发起最多 **3 次小请求**，每次最多 **5 秒**。这一步需要网络连接，只检查请求能否完成。出现「名称解析失败」「连接未建立」「加密连接失败」时，按报告里的提示查对应环节。[检查目标、流量预算和报告保存方法](docs/runbooks/beginner-check.md)

## RG-X60 PRO 刷机

按自己的硬件版本选择教程。首刷案例针对 V2.00 硬件，从原厂系统开始。

- [下载并校验对应的固件文件](docs/archive/x60-pro-firmware-preparation.md)
- [V2.00 从原厂系统首刷 Kwrt 的实测流程](docs/archive/x60-pro-stock-to-kwrt-v2.md)
- [刷机中遇到的问题和解决办法](docs/archive/x60-pro-flashing-troubleshooting.md)

## 按问题找案例

[查看历史案例库](docs/archive/README.md) · [查阅分线路历史记录](docs/archive/latest-progress.md)。历史记录用于复盘，当天能否开播要按现场实测判断。

## 需要进一步排查

- 想检查指定线路或固定大小的文件，先看 [进阶准备](docs/runbooks/advanced-start.md)，再按 [分层决策树](docs/runbooks/decision-tree.md) 和 [采集与测量](docs/runbooks/measurement-guide.md)。
- 已经找到一个可能有效的参数，先记录原配置，再按 [单项实验卡](docs/runbooks/experiment-card.md) 和 [验收与回滚](docs/runbooks/acceptance-and-rollback.md) 做对照。
- 已有排查记录，准备交接给别人，先看 [历史记录](docs/archive/latest-progress.md) 和 [案例索引里的交接入口](docs/archive/README.md#agent-接手与深入排查)。

反馈问题时附上症状、测试条件和「完成 / 尝试」次数。公开前请把地址、Wi-Fi 名称、登录信息、配置备份和原始日志留在私有位置。[故障表单](https://github.com/wukai8775-max/openwrt-vps-streaming-diagnostics/issues/new?template=diagnostic-report.yml) · [公开边界](SECURITY.md)

如果这套方法帮你少踩了坑，欢迎点个 ⭐ Star，方便下次找到，也能让更多做直播网络的人看到。

[贡献指南](CONTRIBUTING.md) · [环境记录](docs/archive/environment.md) · [更新日志](CHANGELOG.md) · [MIT License](LICENSE) · [离线 CI](https://github.com/wukai8775-max/openwrt-vps-streaming-diagnostics/actions/workflows/ci.yml)
