# 工具与监控证据

[日常操作手册](README.md) · [现场测量](measurement-guide.md) · [验收等级](vps-workflow.md#怎样判断验收等级)

先查同一出口、方向、目标和时段有没有可复用的记录。换过 IP 或线路后要重建对应基线。只补缺少的项目，未测写明原因。**工具评分、单次超时或监控告警都不能触发自动切线。**

## 按问题选工具

以下命令供已获准对外测试的自有 VPS 使用，路径相对已备好的工具目录。先核对所列版本、Bash 4.3 以上环境、依赖和流量预算。缺依赖或不允许第三方查询时跳过。

| 要核实什么 | 按需选一项 | 如何记录 |
|---|---|---|
| 新出口的地区、网络归属或风险提示 | [IPQuality 7eb9bd0](https://github.com/xykt/IPQuality/blob/7eb9bd0be893e9fe639afa1f0978242ddbd80309/ip.sh#L2547-L2625) · `bash IPQuality/ip.sh -4 -p -n` | 记地区、ASN、查询来源及分歧。该版本还会访问媒体、邮件和 DNS 黑名单服务，不能用 `-L` 或 `-S` 裁剪 |
| 路由归属与本机网络概况 | [NetQuality 709e767](https://github.com/xykt/NetQuality/blob/709e7670e9b2c8be7fa6cfbfb1d606c789dd5ad9/net.sh#L2974-L3036) · `bash NetQuality/net.sh -4 -p -n -L -S 457` | 默认只看第 1～3 节。若缺三网延迟数据，将本次参数改为 `-S 57` |
| 定位特定方向上的路径变化 | [NextTrace v1.7.7](https://github.com/nxtrace/NTrace-core/blob/c720017216b961111e36c366dde7bfb1a906c939/cmd/cmd.go) · `nexttrace -4 -M -n -d disable-geoip -q 1 -m 24 "$OWN_TEST_IP"` | 提前把变量设为自控目标的 IPv4。记录起点、方向和末端可达性。中间跳不应答不能据此判定业务丢包 |

**避免重复测速。** NetQuality 的 [低流量模式](https://github.com/xykt/NetQuality/blob/709e7670e9b2c8be7fa6cfbfb1d606c789dd5ad9/net.sh#L2231-L2271) 仍可能测第 7 节延迟，[第 5 节](https://github.com/xykt/NetQuality/blob/709e7670e9b2c8be7fa6cfbfb1d606c789dd5ad9/net.sh#L1285-L1296) 还会另调 NextTrace。表中两种参数都跳过第 5、7 节。已有同方向路径记录时不用再跑 NextTrace。

**隐私边界。** 两个 Bash 脚本的 `-p` 禁止整份报告上传和生成链接，`-n` 跳过依赖检查与安装。它们仍会访问外部数据源并发送运行计数，甚至解析 `-h` 或 `-4` 前就可能尝试 IPv4 和 IPv6。NextTrace 示例关闭地图、反向解析和 GeoIP，仍会发送探测包，其 `-p` 表示端口。按[公开边界](../../SECURITY.md)私下保存原始结果，不公开地址、网络名、路径明细、凭据、面板截图或报告链接。

## 从哪吒提取监控证据

如已部署哪吒，先查现有记录。未接入或采样中断就标记缺测。

1. 将现场报障、[服务监控](https://nezha.wiki/guide/services.html)和[告警记录](https://nezha.wiki/guide/notifications.html)对齐到同一时区。记下探测端代号、目标代号、HTTP 或 TCP 等检查方式、采样间隔、异常开始和恢复时间。区分探测端离线和目标检查失败。
2. 比较故障前后及正常对照组的可用性、延迟、CPU 和流量。若只有手机出现异常，回到现场复查 Wi-Fi、出口和应用。监控恢复后仍要用原设备复测。直播需按计划并发完成[真机试播与高峰复测](acceptance-and-rollback.md#手机验收表)。
3. 哪吒的流量统计用于发现趋势。**账期、到期日、计费方向、额度和余量仍向供应商后台或账单核对。** 未核对时标记待查，禁止据此自动切换、续费或退订。

## 交接模板

复制到[离线检查表](../../tools/vps-checklist.html)的备注区。使用线路和组别代号，保留未测项，逐条导出到私有目录。

```text
时间及时区 __　任务／线路代号 __　已测组 __　未测组 __　对照组 __
实例与出口核对 __　地区／ASN／风险来源 __　路径方向或跳测原因 __
监控端→目标 __　检查方式及间隔 __　异常／恢复时段 __　对照组表现 __
账期及余量核对来源／时间 __　未核对项 __
下载完成 __／__　逐路上传 __　负载下小请求 __　失败／未开始 __
实际业务 __　普通／高峰 __　设备数／码率／时长 __　掉帧／重连 __
保留／回退／待查 __　管理入口及对照组复查 __　下一步／负责人 __
```
