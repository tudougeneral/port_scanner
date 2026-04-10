# Port Scanner

多线程端口扫描器，用于渗透测试信息收集阶段。

## 功能特点

- 多线程扫描，速度快
- 常见端口服务识别（HTTP、SSH、MySQL等）
- Banner 抓取，识别服务版本
- 超时控制，避免卡死

## 使用方法

```bash
python port_scanner.py <目标IP>
示例
bash
python port_scanner.py 127.0.0.1
输出示例
text
[*] Scanning 127.0.0.1
[*] Start time: 2026-04-10 22:57:49

[+]   80/tcp - HTTP
[+]  443/tcp - HTTPS
[+]  445/tcp - SMB

[*] Scan completed at 2026-04-10 22:57:50
技术栈
Python 3

socket（网络编程）

threading（多线程）

待优化
支持域名解析

支持自定义端口范围

结果导出功能

增加更多服务识别

作者
tudougeneral

许可证
MIT
