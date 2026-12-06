---
title: 为容器设置内存限制
weight: 20
---

<!--
This page shows how to assign a memory request and a memory limit to a container.
-->
本页说明如何为容器指定内存请求和内存限制。容器可以使用的内存不会超过限制值。

## 准备开始 {#before-you-begin}

你需要一个可用的集群，并已安装 kubectl 命令行工具。

## 设置内存请求与限制 {#set-request-and-limit}

在容器的 `resources` 字段里同时写 `requests` 和 `limits`：

```yaml
# 这一行在代码块里，不是标题
resources:
  requests:
    memory: "64Mi"
  limits:
    memory: "128Mi"
```

### 超出内存限制时会发生什么

如果容器使用的内存超过限制，它会被终止，状态显示为 OOMKilled。节点内存不足时，用量超出请求值的容器最先被驱逐。
