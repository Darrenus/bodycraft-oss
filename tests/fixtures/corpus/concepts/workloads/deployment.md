---
title: Deployment
---

Deployment 为 Pod 提供声明式更新。

## 滚动更新

滚动更新逐步用新版本的 Pod 替换旧版本。`maxSurge` 控制更新期间最多可以多出几个 Pod，`maxUnavailable` 控制最多有几个 Pod 不可用。

## 资源配置

Deployment 本身不设置资源配额，CPU 与内存写在 Pod 模板的容器上。
