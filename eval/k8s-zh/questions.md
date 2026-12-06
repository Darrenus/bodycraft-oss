# Evaluation questions: Chinese Kubernetes documentation

Corpus: `scripts/fetch_k8s_zh.sh` (kubernetes/website at commit 1ca71da). Paths are
relative to `content/zh-cn/docs`, exactly as `bodycraft index` stores them.

**How the labels were made.** Questions and candidate pages were drafted by an AI model
(Claude) from page titles and the folder structure, without running bodycraft, so the
drafts do not lean towards what the system already finds. A person then checks every
question: deletes pages that are not relevant, fixes grades, adds relevant pages that are
missing, rewords or drops questions, and ticks `[x] confirmed` once the labels are right.
Only ticked questions are evaluated, and they are recorded as human judgements. Labels are
frozen before any evaluation runs and are not edited after seeing results.

**Review record.** Reviewed by the repository owner on 2026-12-06. 39 of the 40 questions
were confirmed, with every drafted judgement accepted unchanged; q32 was left unconfirmed
and is not evaluated. Since no draft judgement was corrected, the labels show the drafting
model's reading of the pages as checked by one person, not two independent judgements.
The confirmed labels were then frozen and split (`split.json`, seed 20261206), with the
two pairs that ask the same thing in different words (q13/q14, q23/q24) kept in one half.

**Grades.** `2` the page answers the question. `1` useful but partial, or background.
A page that is not listed counts as not relevant. A label is judged on the page as a reader
sees it on the website, including text pulled in from other files.

**Types.** `term` uses the docs' own terminology; `howto` is a task question in natural
wording; `paraphrase` is worded differently from the docs on purpose; `identifier` names a
command or field; `troubleshoot` starts from a symptom.

Format: `## <id> · <type> · [ ] confirmed`, the question on the next line, then one line per
relevant page: `- <grade> <path>`, optionally followed by the page title.

## q01 · term · [x] confirmed
污点和容忍度是什么？
- 2 concepts/scheduling-eviction/taint-and-toleration.md 污点和容忍度
- 1 reference/glossary/taint.md 污点（Taint）
- 1 reference/glossary/toleration.md 容忍度（Toleration）
- 1 concepts/resource-management/dynamic-resource-allocation/device-taints.md 设备污点与容忍度

## q02 · howto · [x] confirmed
怎么让 Pod 只运行在指定的几台节点上？
- 2 concepts/scheduling-eviction/assign-pod-node.md 将 Pod 指派给节点
- 2 tasks/configure-pod-container/assign-pods-nodes.md 将 Pod 分配给节点
- 2 tasks/configure-pod-container/assign-pods-nodes-using-node-affinity.md 用节点亲和性把 Pod 分配到节点
- 1 tasks/manage-daemon/pods-some-nodes.md 仅在某些节点上运行 Pod
- 1 concepts/scheduling-eviction/taint-and-toleration.md 污点和容忍度

## q03 · paraphrase · [x] confirmed
容器老是因为内存不够被系统杀掉，该怎么处理？
- 2 tasks/configure-pod-container/assign-memory-resource.md 为容器和 Pod 分配内存资源
- 1 concepts/configuration/manage-resources-containers.md 为 Pod 和容器管理资源
- 1 concepts/scheduling-eviction/node-pressure-eviction.md 节点压力驱逐

## q04 · howto · [x] confirmed
如何给命名空间设置 CPU 和内存的总配额？
- 2 tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md 为命名空间配置内存和 CPU 配额
- 2 concepts/policy/resource-quotas.md 资源配额
- 1 concepts/policy/limit-range.md 限制范围（LimitRange）

## q05 · identifier · [x] confirmed
kubectl drain 怎么安全地清空一个节点？
- 2 tasks/administer-cluster/safely-drain-node.md 安全地清空一个节点
- 1 reference/kubectl/generated/kubectl_drain/_index.md kubectl drain
- 1 tasks/run-application/configure-pdb.md 为应用程序设置干扰预算

## q06 · paraphrase · [x] confirmed
节点维护的时候，怎样保证应用至少还有几个副本在运行？
- 2 tasks/run-application/configure-pdb.md 为应用程序设置干扰预算
- 2 concepts/workloads/pods/disruptions.md 干扰（Disruptions）
- 1 tasks/administer-cluster/safely-drain-node.md 安全地清空一个节点
- 1 reference/glossary/pod-disruption-budget.md Pod 干扰预算（PDB）

## q07 · troubleshoot · [x] confirmed
Pod 一直处于 Pending 状态，怎么排查？
- 2 tasks/debug/debug-application/debug-pods.md 调试 Pod
- 2 tasks/debug/debug-application/debug-running-pod.md 调试运行中的 Pod
- 1 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期

## q08 · troubleshoot · [x] confirmed
容器反复重启，状态显示 CrashLoopBackOff，怎么查原因？
- 2 tasks/debug/debug-application/debug-pods.md 调试 Pod
- 1 tasks/debug/debug-application/debug-running-pod.md 调试运行中的 Pod
- 1 tasks/debug/debug-application/determine-reason-pod-failure.md 确定 Pod 失败的原因
- 1 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期

## q09 · howto · [x] confirmed
怎么进入正在运行的容器里执行命令？
- 2 tasks/debug/debug-application/get-shell-running-container.md 获取正在运行容器的 Shell
- 1 reference/kubectl/generated/kubectl_exec/_index.md kubectl exec
- 1 tasks/debug/debug-application/debug-running-pod.md 调试运行中的 Pod

## q10 · identifier · [x] confirmed
用 kubectl port-forward 访问集群里的应用
- 2 tasks/access-application-cluster/port-forward-access-application-cluster.md 使用端口转发来访问集群中的应用
- 1 reference/kubectl/generated/kubectl_port-forward/_index.md kubectl port-forward

## q11 · paraphrase · [x] confirmed
怎么让集群外面的用户访问到我部署的应用？
- 2 concepts/services-networking/service.md 服务（Service）
- 2 tutorials/kubernetes-basics/expose/expose-intro.md 使用 Service 公开你的应用
- 2 tasks/access-application-cluster/service-access-application-cluster.md 使用服务来访问集群中的应用
- 2 tutorials/stateless-application/expose-external-ip-address.md 公开外部 IP 地址以访问集群中的应用
- 1 concepts/services-networking/ingress.md Ingress
- 1 tasks/access-application-cluster/create-external-load-balancer.md 创建外部负载均衡器

## q12 · term · [x] confirmed
Ingress 和 Ingress 控制器有什么区别？
- 2 concepts/services-networking/ingress.md Ingress
- 2 concepts/services-networking/ingress-controllers.md Ingress 控制器
- 1 concepts/services-networking/gateway.md Gateway API
- 1 reference/glossary/ingress.md Ingress

## q13 · howto · [x] confirmed
如何配置存活探针和就绪探针？
- 2 tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md 配置存活、就绪和启动探针
- 2 concepts/workloads/pods/probes.md 存活、就绪和启动探针
- 1 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期

## q14 · paraphrase · [x] confirmed
应用启动很慢，健康检查总在它准备好之前就把它重启了，怎么办？
- 2 tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md 配置存活、就绪和启动探针
- 2 concepts/workloads/pods/probes.md 存活、就绪和启动探针
- 1 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期

## q15 · term · [x] confirmed
ConfigMap 和 Secret 有什么区别？
- 2 concepts/configuration/configmap.md ConfigMap
- 2 concepts/configuration/secret.md Secret
- 1 concepts/security/secrets-good-practices.md Kubernetes Secret 良好实践
- 1 reference/glossary/configmap.md ConfigMap
- 1 reference/glossary/secret.md Secret

## q16 · howto · [x] confirmed
怎么把配置文件以文件的形式挂载进 Pod？
- 2 tasks/configure-pod-container/configure-pod-configmap.md 配置 Pod 使用 ConfigMap
- 1 concepts/configuration/configmap.md ConfigMap
- 1 tutorials/configuration/updating-configuration-via-a-configmap.md 通过 ConfigMap 更新配置

## q17 · howto · [x] confirmed
如何从私有镜像仓库拉取镜像？
- 2 tasks/configure-pod-container/pull-image-private-registry.md 从私有仓库拉取镜像
- 1 concepts/containers/images.md 镜像
- 1 tasks/administer-cluster/kubelet-credential-provider.md 配置 kubelet 镜像凭据提供程序

## q18 · howto · [x] confirmed
Deployment 更新出问题了，怎么回滚到上一个版本？
- 2 concepts/workloads/controllers/deployment.md Deployments
- 1 reference/kubectl/generated/kubectl_rollout/kubectl_rollout_undo.md kubectl rollout undo
- 1 tasks/run-application/update-deployment-rolling.md 更新 Deployment 而不中断服务

## q19 · identifier · [x] confirmed
maxSurge 和 maxUnavailable 分别是什么意思？
- 2 concepts/workloads/controllers/deployment.md Deployments
- 1 tasks/run-application/update-deployment-rolling.md 更新 Deployment 而不中断服务
- 1 tasks/manage-daemon/update-daemon-set.md 对 DaemonSet 执行滚动更新
- 1 concepts/workloads/controllers/statefulset.md StatefulSet

## q20 · term · [x] confirmed
什么时候该用 StatefulSet 而不是 Deployment？
- 2 concepts/workloads/controllers/statefulset.md StatefulSet
- 1 concepts/workloads/controllers/deployment.md Deployments
- 1 tutorials/stateful-application/basic-stateful-set.md StatefulSet 基础
- 1 reference/glossary/statefulset.md StatefulSet

## q21 · paraphrase · [x] confirmed
想让一个任务每天凌晨自动跑一次，怎么配置？
- 2 concepts/workloads/controllers/cron-jobs.md CronJob
- 2 tasks/job/automated-tasks-with-cron-jobs.md 使用 CronJob 运行自动化任务
- 1 reference/glossary/cronjob.md 周期调度任务（CronJob）

## q22 · howto · [x] confirmed
Job 执行完之后，怎么让它自动被清理掉？
- 2 concepts/workloads/controllers/ttlafterfinished.md 已完成 Job 的自动清理
- 1 concepts/workloads/controllers/job.md Job

## q23 · howto · [x] confirmed
如何根据 CPU 使用率自动扩缩 Pod 的副本数？
- 2 concepts/workloads/autoscaling/horizontal-pod-autoscale.md Pod 水平自动扩缩
- 2 tasks/run-application/horizontal-pod-autoscale-walkthrough.md HorizontalPodAutoscaler 演练
- 1 concepts/workloads/autoscaling.md 自动扩缩工作负载
- 1 reference/glossary/horizontal-pod-autoscaler.md Pod 水平自动扩缩器

## q24 · paraphrase · [x] confirmed
访问量突然变大的时候，能不能让服务的实例数自己涨上去？
- 2 concepts/workloads/autoscaling/horizontal-pod-autoscale.md Pod 水平自动扩缩
- 2 tasks/run-application/horizontal-pod-autoscale-walkthrough.md HorizontalPodAutoscaler 演练
- 1 concepts/workloads/autoscaling.md 自动扩缩工作负载
- 1 concepts/cluster-administration/node-autoscaling.md Node 自动扩缩容

## q25 · term · [x] confirmed
持久卷有哪几种访问模式？
- 2 concepts/storage/persistent-volumes.md 持久卷
- 1 tasks/administer-cluster/change-pv-access-mode-readwriteoncepod.md 将 PersistentVolume 的访问模式更改为 ReadWriteOncePod
- 1 reference/glossary/persistent-volume.md 持久卷（Persistent Volume）

## q26 · howto · [x] confirmed
如何修改集群默认的 StorageClass？
- 2 tasks/administer-cluster/change-default-storage-class.md 改变默认 StorageClass
- 1 concepts/storage/storage-classes.md 存储类（StorageClass）
- 1 concepts/storage/dynamic-provisioning.md 动态卷制备

## q27 · howto · [x] confirmed
怎么用网络策略限制 Pod 之间的访问？
- 2 concepts/services-networking/network-policies.md 网络策略
- 2 tasks/administer-cluster/declare-network-policy.md 声明网络策略
- 1 tasks/administer-cluster/network-policy-provider/_index.md 安装网络策略驱动

## q28 · paraphrase · [x] confirmed
只允许前端连后端数据库，别的 Pod 一律不让连，怎么做？
- 2 concepts/services-networking/network-policies.md 网络策略
- 1 tasks/administer-cluster/declare-network-policy.md 声明网络策略

## q29 · troubleshoot · [x] confirmed
集群里的 DNS 解析不了 Service 的名字，怎么排查？
- 2 tasks/administer-cluster/dns-debugging-resolution.md 调试 DNS 问题
- 1 concepts/services-networking/dns-pod-service.md Service 与 Pod 的 DNS
- 1 tasks/debug/debug-application/debug-service.md 调试 Service

## q30 · term · [x] confirmed
RBAC 里 Role 和 ClusterRole 有什么区别？
- 2 reference/access-authn-authz/rbac.md 使用 RBAC 鉴权
- 1 concepts/security/rbac-good-practices.md 基于角色的访问控制良好实践
- 1 reference/glossary/rbac.md 基于角色的访问控制（RBAC）

## q31 · howto · [x] confirmed
怎么让容器以非 root 用户运行？
- 2 tasks/configure-pod-container/security-context.md 为 Pod 或容器配置安全上下文
- 1 concepts/security/pod-security-standards.md Pod 安全性标准
- 1 tasks/configure-pod-container/user-namespaces.md 为 Pod 配置 user 名字空间

## q32 · identifier · [ ] confirmed
怎么在 zsh 里开启 kubectl 命令自动补全？
- 2 tasks/tools/included/optional-kubectl-configs-zsh.md zsh 自动补全
- 1 tasks/tools/install-kubectl-linux.md 在 Linux 系统中安装并设置 kubectl
- 1 tasks/tools/install-kubectl-macos.md 在 macOS 系统上安装和设置 kubectl

## q33 · howto · [x] confirmed
用 kubeadm 搭建高可用的控制平面，要怎么做？
- 2 setup/production-environment/tools/kubeadm/high-availability.md 利用 kubeadm 创建高可用集群
- 1 setup/production-environment/tools/kubeadm/ha-topology.md 高可用拓扑选项
- 1 setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md 使用 kubeadm 创建一个高可用 etcd 集群
- 1 setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md 使用 kubeadm 创建集群

## q34 · troubleshoot · [x] confirmed
kubeadm 集群的证书过期了，怎么续期？
- 2 tasks/administer-cluster/kubeadm/kubeadm-certs.md 使用 kubeadm 进行证书管理
- 1 setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md 对 kubeadm 进行故障排查
- 1 setup/best-practices/certificates.md PKI 证书和要求

## q35 · howto · [x] confirmed
怎么备份和恢复 etcd 的数据？
- 2 tasks/administer-cluster/configure-upgrade-etcd.md 操作 Kubernetes 中的 etcd 集群

## q36 · term · [x] confirmed
Init 容器有什么用？
- 2 concepts/workloads/pods/init-containers.md Init 容器
- 1 tasks/configure-pod-container/configure-pod-initialization.md 配置 Pod 初始化
- 1 tasks/debug/debug-application/debug-init-containers.md 调试 Init 容器
- 1 reference/glossary/init-container.md Init 容器（Init Container）

## q37 · term · [x] confirmed
边车容器和普通容器有什么不同？
- 2 concepts/workloads/pods/sidecar-containers.md 边车容器
- 1 tutorials/configuration/pod-sidecar-containers.md 使用边车（Sidecar）容器
- 1 reference/glossary/sidecar-container.md 边车容器

## q38 · paraphrase · [x] confirmed
节点磁盘快满了，上面的 Pod 被赶走了，这是什么机制？
- 2 concepts/scheduling-eviction/node-pressure-eviction.md 节点压力驱逐
- 1 concepts/storage/ephemeral-storage.md 本地临时存储
- 1 concepts/architecture/garbage-collection.md 垃圾收集

## q39 · identifier · [x] confirmed
用 kubectl logs 查看上一次崩溃的容器的日志
- 2 reference/kubectl/generated/kubectl_logs/_index.md kubectl logs
- 1 concepts/cluster-administration/logging.md 日志架构
- 1 tasks/debug/debug-application/debug-running-pod.md 调试运行中的 Pod

## q40 · term · [x] confirmed
Pod 的 QoS 类有哪几种，是怎么划分的？
- 2 concepts/workloads/pods/pod-qos.md Pod QoS 类
- 2 tasks/configure-pod-container/quality-service-pod.md 配置 Pod 的服务质量
- 1 concepts/configuration/manage-resources-containers.md 为 Pod 和容器管理资源
- 1 reference/glossary/qos-class.md QoS 类（QoS Class）
