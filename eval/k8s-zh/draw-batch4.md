# Batch 4: pages drawn for new questions

Made by `python3 scripts/draw_targets.py --db data/k8s-zh.db --corpus data/k8s-zh/content/zh-cn/docs --labels eval/k8s-zh/questions.md --seed 20261210`, run once on the label file as it stood with 160 questions (commit `054bae0`; run on a later file, it also leaves out the pages batch 4 answers, so the order changes). 306 pages could be drawn. They were taken in this order until every type quota (20 each) was filled, which happened at page 100; each row says what became of the page. No page was skipped. The drawn page is graded 2 in the question written for it.

Where the type with the most quota left did not suit a page, the page got the suitable type with the most quota left:

- Term, before pages 15, 55, 65–70 and 72–74, and (with identifier) before page 49. None of these suited a question asking what something is: a network-policy install task, a guide to APF debug endpoints, a LimitRange task, an API server flag, a signature check, a Job recipe, an upgrade overview, a kubeadm reference page, a proxy setup, a list of kubelet files, another kubeadm reference page, and a walkthrough example.
- Troubleshoot, before pages 77–81, 83–88, 90 and 91, and (with paraphrase) before page 94. None of these suited a question that starts from a symptom: a DRA metadata task, an overview of admission control, a kubeadm reference page, a multi-tenancy guide, a legacy controller, Pod-level resource managers, tracing setup, the ABAC policy format, the kubeadm certs reference (its symptom question, expired certificates, is already q34), a kubectl overview, a decryption task, DRA attribute names, service accounts and bootstrap tokens.
- Paraphrase, before page 35: the page is a debugging guide, so its question starts from a symptom.

One judgement for review: page 65 sets a minimum and maximum memory per container through a LimitRange. The same how-to for CPU is q48, and batch 3 skipped the memory version of q96 for that reason. Here the question starts from the rejection a user sees instead (q225), which q48 does not ask; drop it in review if that counts as the same need.

| # | page | outcome |
|---|---|---|
| 1 | `concepts/scheduling-eviction/kube-scheduler.md` Kubernetes 调度器 | q161 (term) |
| 2 | `concepts/overview/kubernetes-api.md` Kubernetes API | q162 (paraphrase) |
| 3 | `tasks/manage-daemon/update-daemon-set.md` 对 DaemonSet 执行滚动更新 | q163 (troubleshoot) |
| 4 | `tasks/access-application-cluster/access-cluster-services.md` 访问集群上运行的服务 | q164 (howto) |
| 5 | `tasks/administer-cluster/kubeadm/kubeadm-reconfigure.md` 重新配置 kubeadm 集群 | q165 (identifier) |
| 6 | `concepts/workloads/workload-api/disruption-and-priority.md` Pod 组干扰和优先级 | q166 (term) |
| 7 | `tasks/configure-pod-container/static-pod.md` 创建静态 Pod | q167 (howto) |
| 8 | `tutorials/cluster-management/kubelet-standalone.md` 以独立模式运行 kubelet | q168 (paraphrase) |
| 9 | `tutorials/kubernetes-basics/create-cluster/cluster-intro.md` 使用 Minikube 创建集群 | q169 (identifier) |
| 10 | `reference/node/topics-on-dockershim-and-cri-compatible-runtimes.md` 关于 dockershim 移除和使用兼容 CRI 运行时的文章 | q170 (troubleshoot) |
| 11 | `concepts/scheduling-eviction/podgroup-scheduling.md` PodGroup 调度 | q171 (troubleshoot) |
| 12 | `reference/external-api/metrics.v1beta1.md` Kubernetes 指标 (v1beta1) | q172 (identifier) |
| 13 | `reference/setup-tools/kubeadm/kubeadm-join-phase.md` kubeadm join phase | q173 (howto) |
| 14 | `concepts/cluster-administration/node-shutdown.md` 节点关闭 | q174 (paraphrase) |
| 15 | `tasks/administer-cluster/network-policy-provider/calico-network-policy.md` 使用 Calico 提供 NetworkPolicy | q175 (howto) |
| 16 | `setup/best-practices/node-conformance.md` 校验节点设置 | q176 (term) |
| 17 | `reference/setup-tools/kubeadm/kubeadm-alpha.md` kubeadm alpha | q177 (identifier) |
| 18 | `tutorials/stateless-application/canary-deployment.md` 使用金丝雀部署发布版本 | q178 (paraphrase) |
| 19 | `concepts/containers/runtime-class.md` 容器运行时类（Runtime Class） | q179 (term) |
| 20 | `tasks/configure-pod-container/resize-container-resources.md` 调整分配给容器的 CPU 和内存资源 | q180 (troubleshoot) |
| 21 | `tasks/manage-daemon/create-daemon-set.md` 构建一个基本的 DaemonSet | q181 (howto) |
| 22 | `tasks/network/validate-dual-stack.md` 验证 IPv4/IPv6 双协议栈 | q182 (identifier) |
| 23 | `concepts/containers/images.md` 镜像 | q183 (troubleshoot) |
| 24 | `concepts/scheduling-eviction/scheduling-framework.md` 调度框架 | q184 (term) |
| 25 | `reference/access-authn-authz/admission-policy-tutorial.md` 验证和变更准入策略（Validating and Mutating Admission Policies） | q185 (paraphrase) |
| 26 | `tasks/administer-cluster/kubeadm/change-package-repository.md` 更改 Kubernetes 软件包仓库 | q186 (troubleshoot) |
| 27 | `reference/kubectl/conventions.md` kubectl 的用法约定 | q187 (paraphrase) |
| 28 | `tasks/run-application/access-api-from-pod.md` 从 Pod 中访问 Kubernetes API | q188 (howto) |
| 29 | `concepts/cluster-administration/networking.md` 集群网络系统 | q189 (term) |
| 30 | `tasks/debug/debug-application/determine-reason-pod-failure.md` 确定 Pod 失败的原因 | q190 (identifier) |
| 31 | `setup/production-environment/tools/kubeadm/ha-topology.md` 高可用拓扑选项 | q191 (term) |
| 32 | `tutorials/configuration/pod-sidecar-containers.md` 使用边车（Sidecar）容器 | q192 (troubleshoot) |
| 33 | `reference/using-api/health-checks.md` Kubernetes API 健康端点 | q193 (identifier) |
| 34 | `tasks/administer-cluster/network-policy-provider/antrea-network-policy.md` 使用 Antrea 提供 NetworkPolicy | q194 (howto) |
| 35 | `tasks/debug/debug-application/debug-service.md` 调试 Service | q195 (troubleshoot) |
| 36 | `reference/using-api/api-concepts.md` Kubernetes API 概念 | q196 (paraphrase) |
| 37 | `reference/setup-tools/kubeadm/kubeadm-version.md` kubeadm version | q197 (identifier) |
| 38 | `concepts/overview/working-with-objects/common-labels.md` 推荐使用的标签 | q198 (term) |
| 39 | `tasks/network/customize-hosts-file-for-pods.md` 使用 HostAliases 向 Pod /etc/hosts 文件添加条目 | q199 (paraphrase) |
| 40 | `reference/instrumentation/node-metrics.md` 节点指标数据 | q200 (howto) |
| 41 | `reference/access-authn-authz/user-impersonation.md` 用户伪装 | q201 (identifier) |
| 42 | `concepts/services-networking/dual-stack.md` IPv4/IPv6 双协议栈 | q202 (term) |
| 43 | `tasks/administer-cluster/certificates.md` 手动生成证书 | q203 (howto) |
| 44 | `reference/setup-tools/kubeadm/kubeadm-config.md` kubeadm config | q204 (troubleshoot) |
| 45 | `tasks/tools/included/optional-kubectl-configs-pwsh.md` PowerShell 自动补全 | q205 (paraphrase) |
| 46 | `concepts/security/application-security-checklist.md` 应用安全检查清单 | q206 (paraphrase) |
| 47 | `tasks/administer-cluster/namespaces.md` 通过名字空间共享集群 | q207 (howto) |
| 48 | `concepts/workloads/podgroup-api/lifecycle.md` PodGroup 生命周期 | q208 (troubleshoot) |
| 49 | `tutorials/stateless-application/guestbook.md` 示例：使用 Redis 部署 PHP 留言板应用 | q209 (paraphrase) |
| 50 | `concepts/storage/volume-snapshot-classes.md` 卷快照类 | q210 (term) |
| 51 | `reference/issues-security/official-cve-feed.md` 官方 CVE 订阅源 | q211 (identifier) |
| 52 | `tasks/administer-cluster/kubelet-in-userns.md` 以非 root 用户身份运行 Kubernetes 节点组件 | q212 (howto) |
| 53 | `tasks/configure-pod-container/translate-compose-kubernetes.md` 将 Docker Compose 文件转换为 Kubernetes 资源 | q213 (identifier) |
| 54 | `tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md` 使用 CustomResourceDefinition 扩展 Kubernetes API | q214 (troubleshoot) |
| 55 | `reference/debug-cluster/flow-control.md` 流控 | q215 (troubleshoot) |
| 56 | `concepts/storage/storage-capacity.md` 存储容量 | q216 (term) |
| 57 | `tasks/tls/manual-rotation-of-ca-certificates.md` 手动轮换 CA 证书 | q217 (howto) |
| 58 | `reference/node/systemd-watchdog.md` kubelet systemd 看门狗 | q218 (paraphrase) |
| 59 | `tutorials/kubernetes-basics/deploy-app/deploy-intro.md` 使用 kubectl 创建 Deployment | q219 (identifier) |
| 60 | `reference/node/seccomp.md` Seccomp 和 Kubernetes | q220 (term) |
| 61 | `tasks/configure-pod-container/configure-persistent-volume-storage.md` 配置 Pod 以使用 PersistentVolume 作为存储 | q221 (howto) |
| 62 | `tasks/inject-data-application/downward-api-volume-expose-pod-information.md` 通过文件将 Pod 信息呈现给容器 | q222 (paraphrase) |
| 63 | `tasks/administer-cluster/migrating-from-dockershim/migrating-telemetry-and-security-agents.md` 从 dockershim 迁移遥测和安全代理 | q223 (troubleshoot) |
| 64 | `reference/access-authn-authz/webhook.md` Webhook 模式 | q224 (identifier) |
| 65 | `tasks/administer-cluster/manage-resources/memory-constraint-namespace.md` 配置命名空间的最小和最大内存约束 | q225 (troubleshoot) |
| 66 | `tasks/administer-cluster/enable-disable-api.md` 启用/禁用 Kubernetes API | q226 (identifier) |
| 67 | `tasks/administer-cluster/verify-signed-artifacts.md` 验证已签名容器镜像 | q227 (howto) |
| 68 | `tasks/job/parallel-processing-expansion.md` 使用展开的方式进行并行处理 | q228 (paraphrase) |
| 69 | `tasks/administer-cluster/cluster-upgrade.md` 升级集群 | q229 (howto) |
| 70 | `reference/setup-tools/kubeadm/kubeadm-upgrade.md` kubeadm upgrade | q230 (identifier) |
| 71 | `concepts/architecture/controller.md` 控制器 | q231 (term) |
| 72 | `tasks/extend-kubernetes/socks5-proxy-access-api.md` 使用 SOCKS5 代理访问 Kubernetes API | q232 (paraphrase) |
| 73 | `reference/node/kubelet-files.md` kubelet 所使用的本地文件和路径 | q233 (identifier) |
| 74 | `reference/setup-tools/kubeadm/kubeadm-token.md` kubeadm token | q234 (howto) |
| 75 | `concepts/scheduling-eviction/pod-overhead.md` Pod 开销 | q235 (term) |
| 76 | `concepts/architecture/cgroups.md` 关于 CGroup v2 | q236 (term) |
| 77 | `tasks/configure-pod-container/assign-resources/access-dra-device-metadata.md` 访问 DRA 设备元数据 | q237 (paraphrase) |
| 78 | `reference/access-authn-authz/admission-controllers.md` Kubernetes 中的准入控制 | q238 (term) |
| 79 | `reference/setup-tools/kubeadm/kubeadm-kubeconfig.md` kubeadm kubeconfig | q239 (howto) |
| 80 | `concepts/security/multi-tenancy.md` 多租户 | q240 (paraphrase) |
| 81 | `concepts/workloads/controllers/replicationcontroller.md` ReplicationController | q241 (term) |
| 82 | `concepts/overview/working-with-objects/names.md` 对象名称和 ID | q242 (troubleshoot) |
| 83 | `concepts/resource-management/pod-level-resource-managers.md` Pod 级资源管理器 | q243 (term) |
| 84 | `concepts/cluster-administration/system-traces.md` 追踪 Kubernetes 系统组件 | q244 (identifier) |
| 85 | `reference/access-authn-authz/abac.md` 使用 ABAC 鉴权 | q245 (identifier) |
| 86 | `reference/setup-tools/kubeadm/kubeadm-certs.md` kubeadm certs | q246 (howto) |
| 87 | `reference/kubectl/introduction.md` kubectl 介绍 | q247 (paraphrase) |
| 88 | `tasks/administer-cluster/decrypt-data.md` 解密已静态加密的机密数据 | q248 (howto) |
| 89 | `tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md` 使用 kubectl patch 更新 API 对象 | q249 (troubleshoot) |
| 90 | `reference/node/dra-standard-device-attributes.md` 动态资源分配的标准设备属性 | q250 (identifier) |
| 91 | `concepts/security/service-accounts.md` 服务账号 | q251 (term) |
| 92 | `concepts/overview/working-with-objects/owners-dependents.md` 属主与附属 | q252 (troubleshoot) |
| 93 | `concepts/extend-kubernetes/compute-storage-net/device-plugins.md` 设备插件 | q253 (troubleshoot) |
| 94 | `reference/access-authn-authz/bootstrap-tokens.md` 使用启动引导令牌（Bootstrap Tokens）认证 | q254 (term) |
| 95 | `tasks/extend-kubectl/kubectl-plugins.md` 用插件扩展 kubectl | q255 (paraphrase) |
| 96 | `tasks/network/reconfigure-default-service-ip-ranges.md` 重新配置 Kubernetes 默认的 ServiceCIDR | q256 (troubleshoot) |
| 97 | `tasks/configure-pod-container/attach-handler-lifecycle-event.md` 为容器的生命周期事件设置处理函数 | q257 (howto) |
| 98 | `concepts/security/linux-kernel-security-constraints.md` 针对 Pod 和容器的 Linux 内核安全约束 | q258 (paraphrase) |
| 99 | `reference/access-authn-authz/kubelet-tls-bootstrapping.md` TLS 启动引导 | q259 (troubleshoot) |
| 100 | `reference/encodings/kyaml.md` KYAML 参考 | q260 (identifier) |
