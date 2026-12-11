# 日常操作手册

[首页](../../README.md) · [第 0 章 · 基础概念](../concepts/README.md) · [第一次配置，从电脑开始](../tutorials/01-computer.md)

## 今天要做什么

| 任务 | 先确认什么 | 什么时候停下来 |
|---|---|---|
| [新增 VPS](vps-workflow.md#新增-vps) | 单独给候选节点命名，用一台电脑核对出口和目标应用 | 发现已有面板或服务，先查清谁在管理，避免覆盖 |
| [原机换 IP](vps-workflow.md#原机换-ip) | 用供应商控制台确认实例、主机身份和新地址 | 身份不符先核实。旧地址已被回收时，先确认可用备线 |
| [换整台 VPS](vps-workflow.md#换整台-vps) | 保留旧线，按相同时段、目标和负载比较新旧线路 | 单台试用未通过或没有恢复路径时，暂停迁移 |
| [排障](vps-workflow.md#已有线路故障) | 记录故障时段，区分单台、整组或多组异常，找一个正常组对照 | 还没定位到具体环节时，保留现场，暂缓重启或改配置 |

## 从检查到交接

1. **先留恢复入口。** 管理设备留在原网，另一台设备试用。按[开始前的准备](vps-workflow.md#开始前)核实影响范围，私下备份原配置。
2. **只补缺少的证据。** 正在掉线时先看[故障决策树](decision-tree.md)。需要核对出口、路径或历史告警时看[工具与监控证据](tool-evidence.md)。测实际负载时按[测量指南](measurement-guide.md)保留成功、失败和未开始次数。
3. **一台通过，再逐组扩大。** 按[单台试用与验收](vps-workflow.md#单台试用与验收)复测。管理异常、出口不符、业务变差或对照组受影响，立即暂停，按[恢复与清理](acceptance-and-rollback.md#恢复与清理)复查。
4. **留下能接手的记录。** 解压仓库后在本机打开[离线检查表](../../tools/vps-checklist.html)，使用[交接模板](tool-evidence.md#交接模板)。每条线路分别导出并确认保存。历史处理过程可查[案例归档](../archive/README.md)，当前结论以本次实测为准。

## 进一步检查

- [快速读报告](result-examples.md) · [基础检查](beginner-check.md) · [绑定来源和采集两端快照](advanced-start.md)
- [详细配置字段](vps-and-router-setup.md) · [单项实验记录](experiment-card.md) · [完整排查安排](eight-hour-playbook.md)
