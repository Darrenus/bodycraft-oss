# Batch 2: pages drawn for new questions

Made by `python3 scripts/draw_targets.py --db data/k8s-zh.db --corpus data/k8s-zh/content/zh-cn/docs --labels eval/k8s-zh/questions.md --seed 20261206`, run once on the label file as it stood after batch 1 (commit `fc47809`; run on a later file, it also leaves out the pages batch 2 answers, so the order changes). 444 pages could be drawn. They were taken in this order until every type quota was filled; each row says what became of the page. The drawn page is graded 2 in the question written for it.

| # | page | outcome |
|---|---|---|
| 1 | `concepts/workloads/pods/pod-lifecycle.md` Pod 的生命周期 | q41 (identifier) |
| 2 | `tasks/tls/certificate-issue-client-csr.md` 使用 CertificateSigningRequest 为 Kubernetes API 客户端颁发证书 | q42 (identifier) |
| 3 | `reference/setup-tools/kubeadm/kubeadm-reset.md` kubeadm reset | q43 (troubleshoot) |
| 4 | `tasks/manage-kubernetes-objects/imperative-command.md` 使用指令式命令管理 Kubernetes 对象 | q44 (identifier) |
| 5 | `concepts/storage/volume-health-monitoring.md` 卷健康监测 | q45 (troubleshoot) |
| 6 | `concepts/architecture/self-healing.md` Kubernetes 自我修复 | q46 (troubleshoot) |
| 7 | `concepts/cluster-administration/compatibility-version.md` Kubernetes 控制平面组件的兼容版本 | q47 (identifier) |
| 8 | `tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md` 为命名空间配置 CPU 最小和最大约束 | q48 (identifier) |
| 9 | `tasks/debug/debug-application/debug-statefulset.md` 调试 StatefulSet | q49 (troubleshoot) |
| 10 | `concepts/scheduling-eviction/topology-spread-constraints.md` Pod 拓扑分布约束 | q50 (paraphrase) |
| 11 | `tutorials/configuration/configure-redis-using-configmap.md` 使用 ConfigMap 来配置 Redis | q51 (troubleshoot) |
| 12 | `concepts/overview/working-with-objects/labels.md` 标签和选择算符 | q52 (identifier) |
| 13 | `reference/instrumentation/slis.md` Kubernetes 组件 SLI 指标 | q53 (paraphrase) |
| 14 | `tasks/configure-pod-container/configure-bind-mount-options.md` 为卷挂载设置绑定挂载选项 | q54 (term) |
| 15 | `tasks/administer-cluster/network-policy-provider/cilium-network-policy.md` 使用 Cilium 提供 NetworkPolicy | q55 (howto) |
| 16 | `tasks/administer-cluster/ip-masq-agent.md` IP Masquerade Agent 用户指南 | q56 (identifier) |
| 17 | `tasks/configmap-secret/managing-secret-using-config-file.md` 使用配置文件管理 Secret | q57 (troubleshoot) |
| 18 | `tasks/extend-kubernetes/setup-extension-api-server.md` 安装一个扩展的 API server | q58 (paraphrase) |
| 19 | `concepts/scheduling-eviction/scheduler-perf-tuning.md` 调度器性能调优 | q59 (term) |
| 20 | `tasks/administer-cluster/nodelocaldns.md` 在 Kubernetes 集群中使用 NodeLocal DNSCache | q60 (troubleshoot) |
| 21 | `reference/networking/virtual-ips.md` 虚拟 IP 和服务代理 | q61 (identifier) |
| 22 | `concepts/workloads/workload-api/topology-aware-scheduling.md` 拓扑感知工作负载调度 | q62 (paraphrase) |
| 23 | `tasks/configure-pod-container/enforce-standards-admission-controller.md` 通过配置内置准入控制器实施 Pod 安全标准 | q63 (howto) |
| 24 | `concepts/windows/user-guide.md` 在 Kubernetes 中运行 Windows 容器的指南 | q64 (paraphrase) |
| 25 | `tasks/administer-cluster/cpu-management-policies.md` 控制节点上的 CPU 管理策略 | q65 (term) |
| 26 | `concepts/storage/volume-pvc-datasource.md` CSI 卷克隆 | q66 (identifier) |
| 27 | `concepts/services-networking/cluster-ip-allocation.md` Service ClusterIP 分配 | q67 (troubleshoot) |
| 28 | `concepts/security/windows-security.md` Windows 节点的安全性 | q68 (term) |
| 29 | `reference/access-authn-authz/service-accounts-admin.md` 管理服务账号 | q69 (identifier) |
| 30 | `tutorials/kubernetes-basics/explore/explore-intro.md` 查看 Pod 和节点 | q70 (troubleshoot) |
| 31 | `concepts/extend-kubernetes/api-extension/custom-resources.md` 定制资源 | q71 (paraphrase) |
| 32 | `tasks/administer-cluster/sysctl-cluster.md` 在 Kubernetes 集群中使用 sysctl | q72 (term) |
| 33 | `tasks/access-application-cluster/connecting-frontend-backend.md` 使用 Service 把前端连接到后端 | q73 (paraphrase) |
| 34 | `tasks/debug/debug-cluster/kubectl-node-debug.md` 用 Kubectl 调试 Kubernetes 节点 | q74 (identifier) |
| 35 | `reference/using-api/deprecation-guide.md` 已弃用 API 的迁移指南 | q75 (troubleshoot) |
| 36 | `tutorials/stateful-application/zookeeper.md` 运行 ZooKeeper，一个分布式协调系统 | q76 (howto) |
| 37 | `concepts/architecture/mixed-version-proxy.md` 混合版本代理 | q77 (term) |
| 38 | `tasks/configure-pod-container/configure-gmsa.md` 为 Windows Pod 和容器配置 GMSA | q78 (identifier) |
| 39 | `concepts/workloads/pods/pod-hostname.md` Pod 主机名 | q79 (troubleshoot) |
| 40 | `tasks/tls/managing-tls-in-a-cluster.md` 管理集群中的 TLS 认证 | q80 (paraphrase) |
| 41 | `concepts/cluster-administration/proxies.md` Kubernetes 中的代理 | q81 (term) |
| 42 | `tasks/debug/debug-cluster/troubleshoot-kubectl.md` kubectl 故障排查 | q82 (troubleshoot) |
| 43 | `concepts/storage/ephemeral-volumes.md` 临时卷 | q83 (identifier) |
| 44 | `tasks/administer-cluster/topology-manager.md` 控制节点上的拓扑管理策略 | q84 (paraphrase) |
| 45 | `tasks/debug/debug-cluster/local-debugging.md` 使用 telepresence 在本地开发和调试服务 | q85 (identifier) |
| 46 | `reference/setup-tools/kubeadm/kubeadm-init-phase.md` kubeadm init phase | q86 (term) |
| 47 | `tasks/configure-pod-container/configure-service-account.md` 为 Pod 配置服务账号 | q87 (troubleshoot) |
| 48 | `concepts/storage/volume-populators-and-data-sources.md` 卷填充器（Populator）与数据源 | q88 (paraphrase) |
| 49 | `concepts/cluster-administration/swap-memory-management.md` 交换内存管理 | q89 (term) |
| 50 | `tasks/administer-cluster/extended-resource-node.md` 为节点发布扩展资源 | q90 (howto) |
| 51 | `tutorials/stateful-application/basic-stateful-set.md` StatefulSet 基础 | q91 (identifier) |
| 52 | `tasks/debug/debug-application/debug-init-containers.md` 调试 Init 容器 | q92 (troubleshoot) |
| 53 | `tasks/administer-cluster/kms-provider.md` 使用 KMS 驱动进行数据加密 | q93 (paraphrase) |
| 54 | `reference/networking/ports-and-protocols.md` 端口和协议 | q94 (term) |
| 55 | `tutorials/security/seccomp.md` 使用 seccomp 限制容器的系统调用 | q95 (howto) |
| 56 | `tasks/administer-cluster/manage-resources/cpu-default-namespace.md` 为命名空间配置默认的 CPU 请求和限制 | q96 (identifier) |
| 57 | `reference/setup-tools/kubeadm/kubeadm-alpha.md` kubeadm alpha | skipped: the page only says there are currently no commands under `kubeadm alpha`; nothing to ask |
| 58 | `concepts/architecture/leases.md` 租约（Lease） | q97 (paraphrase) |
| 59 | `tasks/job/fine-parallel-processing-work-queue.md` 使用工作队列进行精细的并行处理 | q98 (howto) |
| 60 | `tasks/tools/included/optional-kubectl-configs-fish.md` fish 自动补全 | skipped: only an identifier question suits it, and that quota was full (it is also close to q32, left unconfirmed) |
| 61 | `reference/setup-tools/kubeadm/kubeadm-certs.md` kubeadm certs | skipped: same need as q34 (renewing kubeadm certificates) |
| 62 | `concepts/scheduling-eviction/pod-priority-preemption.md` Pod 优先级和抢占 | q99 (troubleshoot) |
| 63 | `concepts/scheduling-eviction/gang-scheduling.md` 编组调度（Gang Scheduling） | q100 (term) |
