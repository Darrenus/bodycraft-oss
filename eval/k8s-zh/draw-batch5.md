# Batch 5: pages drawn for new questions

Made by `python3 scripts/draw_targets.py --db data/k8s-zh.db --corpus data/k8s-zh/content/zh-cn/docs --labels eval/k8s-zh/questions.md --seed 202612105`, run once on the label file as it stood with 260 questions (commit `def0700`; run on a later file, it also leaves out the pages batch 5 answers, so the order changes). 203 pages could be drawn. They were taken in this order until every type quota (30 each) was filled, which happened at page 174; each row says what became of the page, and pages 175 to 203 were not used. 20 pages were skipped because their question would repeat a need already asked, and 4 got no question because they suited only types that were already full. The drawn page is graded 2 in the question written for it.

Where the type with the most quota left did not suit a page, the page got the suitable type with the most quota left. The check script replays every choice; these are the pages where that happened:

- Troubleshoot, before pages 5–7, 10, 42, 44–46, 48, 49, 51, 52, 54, 57–59, 76, 111, 118, 124, 148, 153, 154, 157, 165 and 167; together with term before page 24; with howto before pages 95, 107–109, 113, 116, 121, 122, 138, 140, 141, 143 and 159–162; and with howto and identifier before pages 80, 105 and 136. None of these pages starts from a failure a user would see: they are introductions, policies, reference pages, configuration guides, lists of good practice, and tutorials whose steps work as written. Page 24, a configuration task, also defines no term worth asking about.
- Howto, in the groups above and before pages 66, 102, 103 and 133, and with identifier before pages 86 and 87. These are concept and reference pages with no procedure, or pages whose procedure is already asked: page 86's how-to is q160, page 140's is q319, page 159's is q42 and page 162's is q203.
- Term, before pages 26, 30, 31, 33, 34 and 35: task pages (an env-file recipe, the kubeadm install, an access-mode migration, kubeadm flag customisation, a PodSecurityPolicy mapping table, the Dashboard), none of which defines a term worth asking about.
- Identifier, before pages 80, 83, 84, 86, 87, 105 and 136: page 83's command (kubectl scale on a StatefulSet) is already q91, and the other pages name no field or command worth asking about by name.
- Paraphrase, before page 62: the page is about one API object, and a question in plain words would have to name it anyway.

Judgements for review, each a question kept although a reader could count it as a need already asked; drop any of them in review if so:

- q309 (page 53) starts from a Pod that cannot be scheduled. The general Pending question is q07; this one names the cause (a CPU limit with no request, so the request is set to the limit).
- q339 (page 86) asks what user namespaces are and how IDs are mapped; q160 asks how to turn them on.
- q362 (page 114) asks how to label one namespace; q312 (page 58) asks how the three modes differ, and q63 sets a cluster-wide default.
- q372 (page 124) deploys WordPress with MySQL through Kustomize; q371 (page 123) runs a single MySQL with a Deployment.
- q408 (page 169) asks about the finalizer on a LoadBalancer Service; q393 (page 149) asks about finalizers in general.
- Page 165 lists certified providers through a generated table; if the indexed text holds nothing to answer q405 with, drop it.

| # | page | outcome |
|---|---|---|
| 1 | `tasks/configure-pod-container/assign-resources/set-up-dra-cluster.md` 在集群中安装 DRA | q261 (howto) |
| 2 | `reference/access-authn-authz/manifest-admission-control.md` 基于清单的准入控制 | q262 (paraphrase) |
| 3 | `concepts/workloads/workload-api/policies.md` PodGroup 调度策略 | q263 (identifier) |
| 4 | `tasks/manage-hugepages/scheduling-hugepages.md` 管理巨页（HugePage） | q264 (term) |
| 5 | `concepts/windows/intro.md` Kubernetes 中的 Windows 容器 | q265 (paraphrase) |
| 6 | `reference/deprecation-policy.md` Kubernetes 弃用策略 | q266 (term) |
| 7 | `reference/scheduling/config.md` 调度器配置 | q267 (identifier) |
| 8 | `tasks/administer-cluster/node-overprovisioning.md` 为集群超配节点容量 | q268 (troubleshoot) |
| 9 | `tutorials/stateful-application/cassandra.md` 示例：使用 StatefulSet 部署 Cassandra | q269 (howto) |
| 10 | `concepts/resource-management/dynamic-resource-allocation/dra-features.md` DRA 特性 | q270 (term) |
| 11 | `tasks/run-application/scale-deployment.md` 手动水平扩缩 Deployment | q271 (troubleshoot) |
| 12 | `concepts/overview/kubectl.md` kubectl 命令行工具 | q272 (paraphrase) |
| 13 | `tutorials/cluster-management/provision-swap-memory.md` 在 Kubernetes 节点上配置交换内存 | q273 (howto) |
| 14 | `tutorials/services/pods-and-endpoint-termination-flow.md` 探索 Pod 及其端点的终止行为 | q274 (troubleshoot) |
| 15 | `tasks/access-application-cluster/configure-dns-cluster.md` 为集群配置 DNS | q275 (identifier) |
| 16 | `tasks/debug/debug-cluster/windows.md` Windows 调试技巧 | q276 (troubleshoot) |
| 17 | `tutorials/services/source-ip.md` 使用源 IP | q277 (identifier) |
| 18 | `tasks/run-application/update-deployment-rolling.md` 更新 Deployment 而不中断服务 | q278 (howto) |
| 19 | `setup/production-environment/container-runtimes.md` 容器运行时 | q279 (term) |
| 20 | `concepts/overview/working-with-objects/object-management.md` Kubernetes 对象管理 | q280 (paraphrase) |
| 21 | `tasks/administer-cluster/securing-a-cluster.md` 保护集群 | q281 (howto) |
| 22 | `tasks/debug/debug-cluster/crictl.md` 使用 crictl 对 Kubernetes 节点进行调试 | q282 (identifier) |
| 23 | `concepts/containers/container-environment.md` 容器环境 | q283 (paraphrase) |
| 24 | `tasks/extend-kubernetes/configure-aggregation-layer.md` 配置聚合层 | q284 (identifier) |
| 25 | `reference/access-authn-authz/extensible-admission-controllers.md` 动态准入控制 | q285 (troubleshoot) |
| 26 | `tasks/inject-data-application/define-environment-variable-via-file.md` 使用 Init 容器定义环境变量值 | q286 (howto) |
| 27 | `concepts/security/hardening-guide/authentication-mechanisms.md` 加固指南 - 身份认证机制 | q287 (term) |
| 28 | `tasks/administer-cluster/kubelet-config-file.md` 通过配置文件设置 kubelet 参数 | q288 (troubleshoot) |
| 29 | `concepts/workloads/management.md` 管理工作负载 | q289 (paraphrase) |
| 30 | `setup/production-environment/tools/kubeadm/install-kubeadm.md` 安装 kubeadm | q290 (troubleshoot) |
| 31 | `tasks/administer-cluster/change-pv-access-mode-readwriteoncepod.md` 将 PersistentVolume 的访问模式更改为 ReadWriteOncePod | q291 (howto) |
| 32 | `tasks/tools/included/optional-kubectl-configs-fish.md` fish 自动补全 | skipped: same need as q32 (turning on kubectl completion in a shell), for fish instead of zsh |
| 33 | `setup/production-environment/tools/kubeadm/control-plane-flags.md` 使用 kubeadm API 定制组件 | q292 (identifier) |
| 34 | `reference/access-authn-authz/psp-to-pod-security-standards.md` 从 PodSecurityPolicy 映射到 Pod 安全性标准 | q293 (paraphrase) |
| 35 | `tasks/access-application-cluster/web-ui-dashboard.md` 部署和访问 Kubernetes 仪表板（Dashboard） | q294 (howto) |
| 36 | `tasks/inject-data-application/environment-variable-expose-pod-information.md` 通过环境变量将 Pod 信息呈现给容器 | skipped: same need as q222 (a container learning its own Pod's fields without calling the API), through environment variables instead of a volume |
| 37 | `concepts/scheduling-eviction/node-declared-features.md` 节点声明式特性 | q295 (term) |
| 38 | `reference/access-authn-authz/authentication.md` 用户认证 | q296 (term) |
| 39 | `tasks/administer-cluster/migrating-from-dockershim/find-out-runtime-you-use.md` 查明节点上所使用的容器运行时 | q297 (identifier) |
| 40 | `concepts/overview/components.md` Kubernetes 组件 | q298 (term) |
| 41 | `concepts/cluster-administration/flow-control.md` API 优先级和公平性 | q299 (paraphrase) |
| 42 | `reference/networking/service-protocols.md` Service 所用的协议 | q300 (identifier) |
| 43 | `tasks/administer-cluster/quota-api-object.md` 配置 API 对象配额 | skipped: same need as q111 (capping how many objects of a kind a namespace may hold), for PersistentVolumeClaims instead of Pods |
| 44 | `concepts/overview/working-with-objects/storage-version.md` 存储版本 | q301 (term) |
| 45 | `tasks/configure-pod-container/share-process-namespace.md` 在 Pod 中的容器之间共享进程命名空间 | q302 (paraphrase) |
| 46 | `setup/production-environment/tools/kubeadm/dual-stack-support.md` 使用 kubeadm 支持双协议栈 | q303 (howto) |
| 47 | `tasks/job/pod-failure-policy.md` 使用 Pod 失效策略处理可重试和不可重试的 Pod 失效 | q304 (troubleshoot) |
| 48 | `concepts/workloads/autoscaling.md` 自动扩缩工作负载 | q305 (term) |
| 49 | `reference/issues-security/security.md` Kubernetes 安全和信息披露 | q306 (howto) |
| 50 | `tasks/administer-cluster/migrating-from-dockershim/change-runtime-containerd.md` 将节点上的容器运行时从 Docker Engine 改为 containerd | skipped: same need as q170 (moving a node off Docker Engine after dockershim was removed) |
| 51 | `tasks/configure-pod-container/assign-pod-level-resources.md` 分配 Pod 级别 CPU 和内存资源 | q307 (identifier) |
| 52 | `concepts/extend-kubernetes/compute-storage-net/network-plugins.md` 网络插件 | q308 (paraphrase) |
| 53 | `tasks/configure-pod-container/assign-cpu-resource.md` 为容器和 Pods 分配 CPU 资源 | q309 (troubleshoot) |
| 54 | `tasks/manage-kubernetes-objects/kustomization.md` 使用 Kustomize 对 Kubernetes 对象进行声明式管理 | q310 (howto) |
| 55 | `tasks/tools/included/kubectl-convert-overview.md` kubectl-convert 概述 | skipped: same need as q75 (manifests failing after an upgrade removed their API version); kubectl-convert is the tool that answer points to |
| 56 | `concepts/policy/node-resource-managers.md` 节点资源管理器 | skipped: same need as q146 (what the kubelet's topology, CPU, memory and device managers each do) |
| 57 | `tasks/configmap-secret/managing-secret-using-kustomize.md` 使用 Kustomize 管理 Secret | q311 (identifier) |
| 58 | `concepts/security/pod-security-admission.md` Pod 安全性准入 | q312 (term) |
| 59 | `tutorials/security/apparmor.md` 使用 AppArmor 限制容器对资源的访问 | q313 (identifier) |
| 60 | `reference/using-api/server-side-apply.md` 服务器端应用（Server-Side Apply） | q314 (troubleshoot) |
| 61 | `concepts/cluster-administration/admission-webhooks-good-practices.md` Admission Webhook 良好实践 | q315 (troubleshoot) |
| 62 | `concepts/workloads/compositepodgroup-api/lifecycle.md` CompositePodGroup 生命周期 | q316 (term) |
| 63 | `concepts/scheduling-eviction/workload-aware-preemption.md` 工作负载感知的抢占 | q317 (paraphrase) |
| 64 | `reference/kubectl/jsonpath.md` JSONPath 支持 | q318 (troubleshoot) |
| 65 | `tasks/configure-pod-container/configure-projected-volume-storage.md` 配置 Pod 使用投射卷作存储 | q319 (paraphrase) |
| 66 | `reference/external-api/custom-metrics.v1beta2.md` Kubernetes 自定义指标 (v1beta2) | q320 (identifier) |
| 67 | `tasks/extend-kubernetes/configure-multiple-schedulers.md` 配置多个调度器 | q321 (howto) |
| 68 | `tasks/configure-pod-container/extended-resource.md` 为容器分派扩展资源 | q322 (howto) |
| 69 | `tasks/administer-cluster/kubeadm/kubeadm-upgrade.md` 升级 kubeadm 集群 | q323 (troubleshoot) |
| 70 | `concepts/services-networking/topology-aware-routing.md` 拓扑感知路由 | q324 (paraphrase) |
| 71 | `reference/node/node-status.md` 节点状态 | q325 (term) |
| 72 | `reference/setup-tools/kubeadm/kubeadm-reset-phase.md` kubeadm reset phase | q326 (identifier) |
| 73 | `reference/instrumentation/cri-pod-container-metrics.md` CRI Pod 和容器指标 | q327 (paraphrase) |
| 74 | `concepts/storage/volume-attributes-classes.md` 卷属性类 | q328 (term) |
| 75 | `concepts/cluster-administration/logging.md` 日志架构 | q329 (howto) |
| 76 | `reference/instrumentation/understand-psi-metrics.md` 了解压力阻塞信息（PSI）指标 | q330 (term) |
| 77 | `concepts/workloads/pods/scheduling-group.md` 调度组 | q331 (troubleshoot) |
| 78 | `concepts/overview/working-with-objects/annotations.md` 注解 | q332 (paraphrase) |
| 79 | `tutorials/security/cluster-level-pss.md` 在集群级别应用 Pod 安全标准 | skipped: same need as q63 (a cluster-wide default Pod Security level with exempt namespaces), here as a tutorial |
| 80 | `concepts/architecture/cloud-controller.md` 云控制器管理器 | q333 (term) |
| 81 | `concepts/scheduling-eviction/api-eviction.md` API 发起的驱逐 | q334 (troubleshoot) |
| 82 | `tutorials/kubernetes-basics/update/update-intro.md` 执行滚动更新 | q335 (howto) |
| 83 | `tasks/run-application/scale-stateful-set.md` 扩缩 StatefulSet | q336 (troubleshoot) |
| 84 | `tasks/access-application-cluster/communicate-containers-same-pod-shared-volume.md` 同 Pod 内的容器使用共享卷通信 | q337 (paraphrase) |
| 85 | `concepts/containers/container-lifecycle-hooks.md` 容器生命周期回调 | q338 (identifier) |
| 86 | `concepts/workloads/pods/user-namespaces.md` 用户命名空间 | q339 (term) |
| 87 | `concepts/containers/cri.md` 容器运行时接口（CRI） | q340 (term) |
| 88 | `tasks/debug/debug-cluster/audit.md` 审计 | q341 (howto) |
| 89 | `concepts/configuration/organize-cluster-access-kubeconfig.md` 使用 kubeconfig 文件组织集群访问 | skipped: same need as q117 (switching kubectl between several clusters) |
| 90 | `reference/node/device-plugin-api-versions.md` Kubelet 设备管理器 API 版本 | q342 (identifier) |
| 91 | `tutorials/hello-minikube.md` 你好，Minikube | skipped: same need as q169 (starting a learning cluster on your own machine with minikube) |
| 92 | `setup/best-practices/cluster-large.md` 大规模集群的注意事项 | q343 (paraphrase) |
| 93 | `tutorials/cluster-management/namespaces-walkthrough.md` 名字空间演练 | skipped: same need as q207 (creating namespaces to split one cluster into development and production) |
| 94 | `reference/kubectl/quick-reference.md` kubectl 快速参考 | q344 (identifier) |
| 95 | `concepts/services-networking/gateway.md` Gateway API | q345 (paraphrase) |
| 96 | `tasks/debug/debug-cluster/monitor-node-health.md` 节点健康监测 | q346 (howto) |
| 97 | `concepts/workloads/pods/static-pods.md` 静态 Pod | q347 (troubleshoot) |
| 98 | `tasks/extend-kubernetes/http-proxy-access-api.md` 使用 HTTP 代理访问 Kubernetes API | skipped: same need as q132 (calling the API with curl and no kubectl); kubectl proxy is the route that answer takes |
| 99 | `concepts/cluster-administration/system-logs.md` 系统日志 | q348 (identifier) |
| 100 | `concepts/workloads/pods/pod-condition.md` Pod 状况 | q349 (troubleshoot) |
| 101 | `tasks/run-application/run-stateless-application-deployment.md` 使用 Deployment 运行一个无状态应用 | skipped: same need as q219 (deploying a first application with a Deployment and checking it) |
| 102 | `concepts/storage/windows-storage.md` Windows 存储 | q350 (paraphrase) |
| 103 | `setup/best-practices/multiple-zones.md` 运行于多可用区环境 | q351 (term) |
| 104 | `tutorials/cluster-management/admission-policies.md` 探索验证与变更准入策略 | q352 (howto) |
| 105 | `tasks/debug/debug-cluster/resource-usage-monitoring.md` 资源监控工具 | q353 (term) |
| 106 | `reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md` kubeadm upgrade phases | q354 (identifier) |
| 107 | `concepts/cluster-administration/node-autoscaling.md` Node 自动扩缩容 | q355 (paraphrase) |
| 108 | `concepts/cluster-administration/kube-state-metrics.md` Kubernetes 对象状态的指标 | q356 (identifier) |
| 109 | `concepts/cluster-administration/observability.md` 可观测性 | q357 (term) |
| 110 | `reference/issues-security/issues.md` Kubernetes 问题追踪 | q358 (howto) |
| 111 | `concepts/services-networking/service-traffic-policy.md` 服务内部流量策略 | q359 (paraphrase) |
| 112 | `tasks/inject-data-application/define-command-argument-container.md` 为容器设置启动时要执行的命令和参数 | q360 (troubleshoot) |
| 113 | `concepts/security/hardening-guide/scheduler.md` 加固指南 - 调度器配置 | q361 (identifier) |
| 114 | `tutorials/security/ns-level-pss.md` 在名字空间级别应用 Pod 安全标准 | q362 (howto) |
| 115 | `concepts/scheduling-eviction/pod-scheduling-readiness.md` Pod 调度就绪态 | q363 (troubleshoot) |
| 116 | `reference/access-authn-authz/node.md` 使用 Node 鉴权 | q364 (term) |
| 117 | `reference/kubectl/kuberc.md` kubectl 用户偏好设置（kuberc） | q365 (howto) |
| 118 | `reference/kubectl/docker-cli-to-kubectl.md` 适用于 Docker 用户的 kubectl | q366 (paraphrase) |
| 119 | `tasks/configure-pod-container/create-hostprocess-pod.md` 创建 Windows HostProcess Pod | q367 (troubleshoot) |
| 120 | `reference/using-api/declarative-validation.md` 声明式 API 验证 | q368 (identifier) |
| 121 | `concepts/resource-management/dynamic-resource-allocation/dra-observability.md` 动态资源的可观测性 | q369 (paraphrase) |
| 122 | `concepts/security/api-server-bypass-risks.md` Kubernetes API 服务器旁路风险 | q370 (term) |
| 123 | `tasks/run-application/run-single-instance-stateful-application.md` 运行一个单实例有状态应用 | q371 (howto) |
| 124 | `tutorials/stateful-application/mysql-wordpress-persistent-volume.md` 示例：使用持久卷部署 WordPress 和 MySQL | q372 (howto) |
| 125 | `tasks/administer-cluster/migrating-from-dockershim/troubleshooting-cni-plugin-related-errors.md` 排查 CNI 插件相关的错误 | q373 (troubleshoot) |
| 126 | `tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md` 升级 Linux 节点 | skipped: same need as q135 (upgrading a worker node in a kubeadm cluster), for Linux instead of Windows |
| 127 | `tasks/network/extend-service-ip-ranges.md` 扩展 Service IP 范围 | q374 (troubleshoot) |
| 128 | `reference/node/kernel-version-requirements.md` Linux 内核版本要求 | q375 (identifier) |
| 129 | `concepts/workloads/controllers/job.md` Job | q376 (term) |
| 130 | `tasks/configure-pod-container/configure-runasusername.md` 为 Windows 的 Pod 和容器配置 RunAsUserName | q377 (identifier) |
| 131 | `setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md` 对 kubeadm 进行故障排查 | q378 (troubleshoot) |
| 132 | `reference/instrumentation/zpages.md` Kubernetes z-pages | q379 (paraphrase) |
| 133 | `concepts/workloads/workload-api/workloadbuilder.md` 调度构建块 API 与 workloadbuilder 库 | q380 (term) |
| 134 | `tasks/configure-pod-container/resize-pod-resources.md` 调整分配给 Pod 的 CPU 和内存资源 | q381 (howto) |
| 135 | `concepts/security/controlling-access.md` Kubernetes API 访问控制 | q382 (paraphrase) |
| 136 | `concepts/resource-management/dynamic-resource-allocation/how-dra-works.md` DRA 的工作原理 | q383 (paraphrase) |
| 137 | `reference/labels-annotations-taints/audit-annotations.md` 审计注解 | q384 (identifier) |
| 138 | `concepts/workloads/pods/ephemeral-containers.md` 临时容器 | q385 (term) |
| 139 | `tasks/tools/included/optional-kubectl-configs-bash-linux.md` Linux 系统中的 Bash 自动补全功能 | skipped: same need as q32 and q136 (turning on kubectl completion in a shell), for bash on Linux |
| 140 | `concepts/storage/projected-volumes.md` 投射卷 | q386 (identifier) |
| 141 | `setup/best-practices/enforcing-pod-security-standards.md` 强制实施 Pod 安全性标准 | q387 (paraphrase) |
| 142 | `tasks/configure-pod-container/enforce-standards-namespace-labels.md` 使用名字空间标签来实施 Pod 安全性标准 | skipped: same need as q362 (labelling one namespace to enforce baseline and warn on restricted) |
| 143 | `concepts/cluster-administration/dra.md` 集群管理员使用动态资源分配的良好实践 | q388 (paraphrase) |
| 144 | `reference/using-api/cel.md` Kubernetes 中的通用表达式语言 | q389 (troubleshoot) |
| 145 | `tasks/administer-cluster/dns-custom-nameservers.md` 自定义 DNS 服务 | q390 (howto) |
| 146 | `tasks/configure-pod-container/configure-volume-storage.md` 配置 Pod 以使用卷进行存储 | q391 (howto) |
| 147 | `tasks/administer-cluster/manage-resources/memory-default-namespace.md` 为命名空间配置默认的内存请求和限制 | skipped: same need as q96 (LimitRange default and defaultRequest for containers that declare no resources), for memory |
| 148 | `concepts/security/cloud-native-security.md` 云原生安全和 Kubernetes | q392 (term) |
| 149 | `concepts/overview/working-with-objects/finalizers.md` Finalizers | q393 (troubleshoot) |
| 150 | `concepts/scheduling-eviction/running-multiple-schedulers.md` 运行多个调度器 | skipped: same need as q267 and q321 (several scheduler profiles, and a second scheduler beside the default one) |
| 151 | `reference/using-api/client-libraries.md` 客户端库 | q394 (identifier) |
| 152 | `tasks/configure-pod-container/image-volumes.md` Pod 使用镜像卷 | q395 (howto) |
| 153 | `concepts/services-networking/windows-networking.md` Windows 网络 | q396 (term) |
| 154 | `reference/node/kubelet-sync-loop.md` Kubelet 同步循环 | q397 (term) |
| 155 | `reference/node/kubelet-config-directory-merging.md` kubelet 配置目录合并 | skipped: same need as q288 (how the kubelet merges several drop-in configuration files) |
| 156 | `tasks/administer-cluster/migrating-from-dockershim/check-if-dockershim-removal-affects-you.md` 检查移除 Dockershim 是否对你有影响 | skipped: same need as q170 and q223 (what breaks when a node moves off Docker Engine after dockershim was removed) |
| 157 | `reference/kubectl/kubectl.md` kubectl | q398 (identifier) |
| 158 | `concepts/workloads/controllers/replicaset.md` ReplicaSet | q399 (troubleshoot) |
| 159 | `reference/access-authn-authz/certificate-signing-requests.md` 证书和证书签名请求 | q400 (identifier) |
| 160 | `concepts/security/secrets-good-practices.md` Kubernetes Secret 良好实践 | q401 (paraphrase) |
| 161 | `reference/node/node-labels.md` 由 kubelet 填充的节点标签 | q402 (identifier) |
| 162 | `setup/best-practices/certificates.md` PKI 证书和要求 | q403 (term) |
| 163 | `tasks/manage-gpus/scheduling-gpus.md` 调度 GPU | q404 (howto) |
| 164 | `reference/node/swap-behavior.md` Linux 节点的交换（Swap）行为 | no question: the page suits only term and identifier, both full |
| 165 | `setup/production-environment/turnkey-solutions.md` Turnkey 云解决方案 | q405 (paraphrase) |
| 166 | `reference/external-api/external-metrics.v1beta1.md` Kubernetes 外部指标（v1beta1） | no question: the page suits only identifier, which is full |
| 167 | `reference/node/kubelet-checkpoint-api.md` Kubelet Checkpoint API | q406 (howto) |
| 168 | `tasks/administer-cluster/running-cloud-controller.md` Kubernetes 云管理控制器 | q407 (troubleshoot) |
| 169 | `tasks/access-application-cluster/create-external-load-balancer.md` 创建外部负载均衡器 | q408 (troubleshoot) |
| 170 | `tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md` CustomResourceDefinition 的版本 | q409 (howto) |
| 171 | `tasks/job/indexed-parallel-processing-static.md` 使用索引作业完成静态工作分配下的并行处理 | skipped: same need as q376 (Indexed completion mode and how each Pod learns its index) |
| 172 | `tasks/administer-cluster/coredns.md` 使用 CoreDNS 进行服务发现 | no question: the page suits only howto, which is full |
| 173 | `concepts/workloads/pods/advanced-pod-config.md` 高级 Pod 配置 | no question: the page suits only term, paraphrase and identifier, all full |
| 174 | `tasks/administer-cluster/configure-feature-gates.md` 启用或禁用特性门控 | q410 (troubleshoot) |
