# Batch 3: pages drawn for new questions

Made by `python3 scripts/draw_targets.py --db data/k8s-zh.db --corpus data/k8s-zh/content/zh-cn/docs --labels eval/k8s-zh/questions.md --seed 20261209`, run once on the label file as it stood with 100 questions (commit `e58af04`; run on a later file, it also leaves out the pages batch 3 answers, so the order changes). 376 pages could be drawn. They were taken in this order until every type quota (12 each) was filled; each row says what became of the page. The drawn page is graded 2 in the question written for it.

Troubleshoot had the most quota left before pages 21, 26–31, 33–36 and 52. Those pages got another type because none suited a question that starts from a symptom: a device-allocation task, a kubectl output recipe, kubeadm internals, a list of add-ons, a kubeadm reference page, a proxy setup, a hardening guide, an API access task, a memory manager guide, field selectors, a Windows upgrade task and a security checklist.

| # | page | outcome |
|---|---|---|
| 1 | `concepts/storage/storage-classes.md` 存储类（StorageClass） | q101 (term) |
| 2 | `tasks/run-application/delete-stateful-set.md` 删除 StatefulSet | q102 (howto) |
| 3 | `reference/access-authn-authz/authorization.md` 鉴权 | q103 (paraphrase) |
| 4 | `setup/production-environment/tools/kubeadm/kubelet-integration.md` 使用 kubeadm 配置集群中的每个 kubelet | q104 (identifier) |
| 5 | `concepts/cluster-administration/system-metrics.md` Kubernetes 系统组件指标 | q105 (troubleshoot) |
| 6 | `tutorials/cluster-management/use-pod-level-resource-managers.md` 使用 Pod 级资源与 kubelet 资源管理器 | q106 (howto) |
| 7 | `concepts/extend-kubernetes/operator.md` Operator 模式 | q107 (term) |
| 8 | `tasks/tools/included/verify-kubectl.md` 验证 kubectl 的安装效果 | q108 (troubleshoot) |
| 9 | `concepts/scheduling-eviction/resource-bin-packing.md` 资源装箱 | q109 (paraphrase) |
| 10 | `setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md` 使用 kubeadm 创建一个高可用 etcd 集群 | q110 (identifier) |
| 11 | `tasks/administer-cluster/manage-resources/quota-pod-namespace.md` 配置命名空间下 Pod 配额 | q111 (howto) |
| 12 | `tasks/administer-cluster/limit-storage-consumption.md` 限制存储使用量 | q112 (paraphrase) |
| 13 | `setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md` 使用 kubeadm 创建集群 | q113 (identifier) |
| 14 | `reference/node/kubelet-pods-api.md` Kubelet Pods API | q114 (term) |
| 15 | `reference/node/node-lifecycle-conditions.md` | q115 (troubleshoot) |
| 16 | `tasks/configure-pod-container/configure-emptydir-volume-mode.md` 在 emptyDir 卷上设置权限 | q116 (identifier) |
| 17 | `tutorials/security/cluster-level-pss.md` 在集群级别应用 Pod 安全标准 | skipped: same need as q63 (a cluster-wide default Pod Security Standard level) |
| 18 | `tasks/access-application-cluster/configure-access-multiple-clusters.md` 配置对多集群的访问 | q117 (howto) |
| 19 | `concepts/security/linux-security.md` Linux 节点的安全性 | q118 (paraphrase) |
| 20 | `concepts/security/rbac-good-practices.md` 基于角色的访问控制良好实践 | q119 (term) |
| 21 | `tasks/configure-pod-container/assign-resources/allocate-devices-dra.md` 使用 DRA 为工作负载分配设备 | q120 (identifier) |
| 22 | `tasks/tls/certificate-rotation.md` 为 kubelet 配置证书轮换 | q121 (troubleshoot) |
| 23 | `tasks/debug/debug-cluster/resource-metrics-pipeline.md` 资源指标管道 | q122 (term) |
| 24 | `tasks/inject-data-application/distribute-credentials-secure.md` 使用 Secret 安全地分发凭据 | q123 (howto) |
| 25 | `concepts/configuration/manage-resources-containers.md` 为 Pod 和容器管理资源 | q124 (paraphrase) |
| 26 | `tasks/access-application-cluster/list-all-running-container-images.md` 列出集群中所有运行容器的镜像 | q125 (identifier) |
| 27 | `reference/setup-tools/kubeadm/implementation-details.md` 实现细节 | q126 (term) |
| 28 | `concepts/cluster-administration/addons.md` 安装扩展（Addon） | q127 (paraphrase) |
| 29 | `reference/setup-tools/kubeadm/kubeadm-join.md` kubeadm join | q128 (howto) |
| 30 | `tasks/extend-kubernetes/setup-konnectivity.md` 设置 Konnectivity 服务 | q129 (howto) |
| 31 | `concepts/security/hardening-guide/dynamic-resource-allocation.md` 强化指南 - 动态资源分配 | q130 (identifier) |
| 32 | `tasks/administer-cluster/kubeadm/adding-linux-nodes.md` 添加 Linux 工作节点 | q131 (troubleshoot) |
| 33 | `tasks/administer-cluster/access-cluster-api.md` 使用 Kubernetes API 访问集群 | q132 (paraphrase) |
| 34 | `tasks/administer-cluster/memory-manager.md` 控制节点上的内存管理策略 | q133 (term) |
| 35 | `concepts/overview/working-with-objects/field-selectors.md` 字段选择算符 | q134 (identifier) |
| 36 | `tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md` 升级 Windows 节点 | q135 (howto) |
| 37 | `tasks/tools/included/optional-kubectl-configs-bash-mac.md` macOS 系统上的 bash 自动补全 | q136 (troubleshoot) |
| 38 | `concepts/storage/storage-limits.md` 特定于节点的卷数限制 | q137 (troubleshoot) |
| 39 | `concepts/security/pod-security-policy.md` Pod 安全策略 | q138 (troubleshoot) |
| 40 | `tasks/administer-cluster/manage-resources/memory-default-namespace.md` 为命名空间配置默认的内存请求和限制 | skipped: same need as q96 (default requests and limits through a LimitRange), for memory instead of CPU |
| 41 | `reference/scheduling/policies.md` 调度策略 | q139 (term) |
| 42 | `concepts/resource-management/dynamic-resource-allocation/dra-api.md` DRA API 对象 | q140 (paraphrase) |
| 43 | `tasks/administer-cluster/switch-to-evented-pleg.md` 从轮询切换为基于 CRI 事件的更新来获取容器状态 | q141 (identifier) |
| 44 | `concepts/configuration/windows-resource-management.md` Windows 节点的资源管理 | q142 (paraphrase) |
| 45 | `tasks/inject-data-application/define-interdependent-environment-variables.md` 定义相互依赖的环境变量 | q143 (howto) |
| 46 | `tutorials/kubernetes-basics/scale/scale-intro.md` 运行多实例的应用 | q144 (term) |
| 47 | `tasks/administer-cluster/use-cascading-deletion.md` 在集群中使用级联删除 | q145 (troubleshoot) |
| 48 | `concepts/resource-management/resource-managers.md` 资源管理器 | q146 (term) |
| 49 | `tasks/configure-pod-container/configure-pod-initialization.md` 配置 Pod 初始化 | q147 (howto) |
| 50 | `tasks/manage-daemon/pods-some-nodes.md` 仅在某些节点上运行 Pod | q148 (paraphrase) |
| 51 | `tutorials/cluster-management/install-use-dra.md` 安装驱动并使用 DRA 来分配设备 | q149 (identifier) |
| 52 | `concepts/security/security-checklist.md` 安全检查清单 | q150 (paraphrase) |
| 53 | `concepts/storage/ephemeral-storage.md` 本地临时存储 | q151 (troubleshoot) |
| 54 | `concepts/services-networking/endpoint-slices.md` EndpointSlice | q152 (term) |
| 55 | `concepts/resource-management/dynamic-resource-allocation/device-taints.md` 设备污点与容忍度 | q153 (identifier) |
| 56 | `concepts/architecture/control-plane-node-communication.md` 节点与控制面之间的通信 | q154 (howto) |
| 57 | `tasks/administer-cluster/reserve-compute-resources.md` 为系统守护进程预留计算资源 | q155 (troubleshoot) |
| 58 | `tasks/manage-daemon/rollback-daemon-set.md` 对 DaemonSet 执行回滚 | q156 (identifier) |
| 59 | `concepts/architecture/nodes.md` 节点 | q157 (term) |
| 60 | `concepts/security/pod-security-standards.md` Pod 安全性标准 | q158 (paraphrase) |
| 61 | `tasks/run-application/force-delete-stateful-set-pod.md` 强制删除 StatefulSet 中的 Pod | q159 (troubleshoot) |
| 62 | `tasks/configure-pod-container/user-namespaces.md` 为 Pod 配置 user 名字空间 | q160 (howto) |
