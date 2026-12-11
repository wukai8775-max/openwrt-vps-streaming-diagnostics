# 实际采集与测量

[中文首页](../../README.md) · [15 分钟入门](quick-start.md) · [English](../../README.en.md)

确认当前设备、来源、固定对象和恢复入口后，再执行这页的实际采集步骤。它沿用已有 SSH 认证，不会自动修改生产配置。原始结果留在本地私有目录，公开反馈使用脱敏计数。

[小请求检查](beginner-check.md#2-对自己的网络做一次小检查) · [完整下载](#2-固定对象完整测五次) · [持续上传](#4-受限持续上传与小请求回归)

## 快速开始：先获得可比较的证据

客户端需要 **Python 3.10+、curl 8.4+**，不需要 pip 安装依赖。Linux/OpenWrt 两端快照只需要 POSIX shell；`ss`、`tc` 等缺少时会明确标为不可用。旧 curl 不会静默取消大小保护。

```sh
git clone https://github.com/wukai8775-max/openwrt-vps-streaming-diagnostics.git
cd openwrt-vps-streaming-diagnostics
python3 -m unittest discover -s tests -v
python3 tools/summarize.py examples/synthetic-downloads.jsonl
umask 077
mkdir -p results
```

合成示例应显示 3 次尝试、2 次完整、1 次部分超时。它只演示失败分母与完整样本统计，没有发起网络请求。[机器可读历史案例](../../examples/case-summary.json) 则是独立格式的人工脱敏摘要，不是新工具的输出。

**示例中的 SSH 别名、源地址、端点和端口都要换成自己的。** `192.0.2.10` / `203.0.113.20` 是文档保留地址，不能用于真实测试。SSH 使用已经正常工作的系统认证，不向脚本提供密码或私钥内容。

### 1. 确认对象，保存两端只读快照

通过系统网络设置或现有接入工具，确认测试设备连接的是目标 SSID/网段。记录它实际获得的 IPv4，沿用可登录的 SSH 别名。业务端口与 SSH 端口不同。

```sh
ROUTER='your-router-alias'
VPS='your-vps-alias'

ssh "$ROUTER" 'sh -s -- --port 8443' < tools/snapshot.sh > results/router-before.txt
ssh "$VPS" 'sh -s -- --port 8443' < tools/snapshot.sh > results/vps-before.txt
```

以上 `8443` 是示例业务端口，要在所有相关 SSH 命令中替换为实际端口。

同步下载期间，另开两个终端采样。各终端重新设置对应的 SSH 别名：

```sh
ssh "$ROUTER" 'sh -s -- --port 8443 --count 300 --interval 2' \
  < tools/sample.sh > results/router-sample.txt
ssh "$VPS" 'sh -s -- --port 8443 --count 300 --interval 2' \
  < tools/sample.sh > results/vps-sample.txt
```

核对目标业务连接及其流量变化。**默认 BBR、监听 socket 或出口 IP，单独都不足以证明实际下载发送连接正在使用 BBR。** 查看活动发送 socket 的算法、RTT、cwnd、重传与队列。完整配置备份另走你已有的管理流程，保存在私密位置；快照工具不会备份配置。

采样的 600 秒上限是 `count × interval` 配置预算，采集命令会增加耗时，不是进程硬截止时间。完整结束标记仅说明采集流程走完；缺失指标仍属不可用。系统 counters 需要增量比较，不能直接换算成某条代理连接的丢包率。

### 2. 固定对象，完整测五次

优先使用自己控制的、已知精确大小的 HTTPS 文件。没有自控对象时，可用下面的公共接口初筛；限流、挑战页、非 200 或大小不符都要记录，换对象后重建基线。

```sh
SOURCE='192.0.2.10'
TEST_URL='https://speed.cloudflare.com/__down?bytes=10000000'

python3 tools/download-test.py --url "$TEST_URL" --bytes 10000000 \
  --source "$SOURCE" --repeat 5 --object-id fixed-10MB --group A0 --dry-run

# 确认计划和流量预算后，去掉 --dry-run 实际执行。
python3 tools/download-test.py --url "$TEST_URL" --bytes 10000000 \
  --source "$SOURCE" --repeat 5 --object-id fixed-10MB --group A0 > results/A0.jsonl
python3 tools/summarize.py results/A0.jsonl > results/A0-summary.json
```

每次最大 90 秒，IPv4、HTTP/1.1、TLS 验证、没有重试和重定向。只有 **curl 退出 0 + HTTP 200 + 精确完成全部字节 + 源地址核对通过** 才算完成。失败分母不会被丢掉，部分下载不冒充完整任务吞吐。

`--object-id` 是人工设定的安全对象标签；只有实际 URL/查询、大小和服务语义相同才能沿用它。汇总按对象标签、大小、超时、绑定、目标与限速条件分组；工具不保存完整 URL，也不能替你证明不同 URL 内容一致。没有固定 `--resolve` 时，远端地址变化会提示重建固定目标基线。

汇总的 `inputs` 按输入文件列出 `runs`：`planned` 是原计划次数，`recorded_attempts` / `recorded_complete` / `recorded_failed` 来自实际记录，`reported_skipped` 是原汇总报告的未开始次数。未开始不计入失败。`error`、`cancelled` 和 `stop_reason` 保留环境错误、取消和目标拒绝等终止原因。若没有最终汇总，`reported_skipped` 为 `null`，不能推断未记录的请求是否启动；只有单条记录、没有计划的合成示例也会提示总计划未知。

汇总脚本退出码 **0** 表示汇总程序正常完成且没有发现上述中断或计数不一致，不代表每次测试成功；**1** 表示发现错误、取消、提前停止、空文件、不完整运行或计数不一致，应查看 JSON 中的 `error`、`stop_reason` 和 `warnings`；**2** 表示输入或处理错误。即使退出码为 1，JSON 报告仍会写入指定文件。`--dry-run` 只生成计划，没有最终测试汇总是正常情况。

`--source` 绑定地址，`--interface` 可替代它强制指定接口；只用接口时，结果的 `local_ipv4` 仍需核实。`--resolve` 可选固定目标 IPv4，同时保留原域名的证书验证。源绑定不保证 DNS 走相同接口；固定 `--resolve` 可减少 DNS/目标变化，但透明代理策略仍要核对。`--noproxy '*'` 只禁用 curl 显式代理。[curl 官方选项说明](https://curl.se/docs/manpage.html#--interface)

### 3. 把本地、跨境、目标侧和完整代理分开

| 独立测试 | 主要检查 |
|---|---|
| 客户端 ↔ 路由器 | 接入质量、接口与本地处理；先核实 ICMP 是否允许 |
| 路由器 ↔ VPS | 两端 TCP 传输；有现成 iperf3 才进入受控测试 |
| VPS → 同一个固定对象 | 目标服务及 VPS 出口是否也慢 |
| 客户端经代理 → 同一对象 | 完整业务路径；与前三层交叉解释 |

不要把四段的速率混成一个平均值。裸 TCP 与 Xray 端口、分流及处理不同；详细 iperf、短抓包和单项实验边界见 [八小时手册](eight-hour-playbook.md)。

### 4. 受限持续上传与小请求回归

选择自己控制、支持 POST 请求体并返回 HTTP 200 的接收端。公共测速接收端可能有限流或使用条款。先从短时间和低负载开始，业务受影响就停止。

```sh
UPLOAD_URL='https://your-controlled-endpoint.example/upload'

python3 tools/upload-test.py --url "$UPLOAD_URL" --source "$SOURCE" \
  --flows 3 --duration 60 --mbps 5 --object-id upload-zero --group load0 --dry-run

python3 tools/upload-test.py --url "$UPLOAD_URL" --source "$SOURCE" \
  --flows 3 --duration 60 --mbps 5 --object-id upload-zero --group load0 > results/load0.jsonl
```

这里的 **5 Mbps 是每条测试流的目标上限**；三条合计约 15 Mbps。工具不会给生产线路设置 15/20 Mbps 限速，也不测线路最大能力。`--duration` 上限 600 秒，启动和收尾开销另计，单组 payload 最多 2 GiB；协议、响应和重传开销另计。`Ctrl-C` 会清理本工具创建的 curl 子进程及临时负载文件。

按计划并发数分开汇总。每条上传记录的 `planned_flows` 表示计划同时启动的流数。旧记录可以沿用同一文件本轮的明确计划，缺少依据则归入未知组。计划三路、实际只启动一路时仍有两路未启动，不能当作三路承载能力已通过。先看本次 `inputs` 中的实测与中断信息，再看 `groups` 中的单流统计。重复测试前请另存上一轮结果，避免覆盖。

```sh
python3 tools/summarize.py results/load0.jsonl
```

在另一个终端运行小请求探针。必须替换实际目标 IPv4 和正确的 HTTPS 域名；默认 `/generate_204` 与状态 204 也应与接收端契约一致：

```sh
python3 tools/probe.py https --source "$SOURCE" \
  --server-ip 203.0.113.20 --host your-probe-host.example \
  --path /generate_204 --status 204 --samples 120 --dry-run

python3 tools/probe.py stun --source "$SOURCE" \
  --server-ip 203.0.113.20 --port 3478 --samples 120 --timeout 2.5 --dry-run
```

去掉 `--dry-run` 并分别重定向到私密结果文件才会发起探测。HTTPS 使用固定 IPv4、证书验证、持久连接和整个请求的截止时间，报告冷连接/重连；STUN 为每次请求生成独立事务 ID，忽略过期回复，可用 `--expect-exit` 核对该探针出口。探针超时率是请求指标，不能替代视频包丢失率。[STUN 协议](https://www.rfc-editor.org/rfc/rfc8489.html)
