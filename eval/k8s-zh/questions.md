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

**Batches.** q01–q40 are batch 1, described above. q41–q100 are batch 2, added to tell
apart differences that 39 questions could not; it was drafted the same way except that its
topics were drawn at random (see the note at the start of batch 2). q101–q160 are batch 3, a fresh test
set written after the held-out half had been reported on six times; its topics were drawn
the same way (see the note at the start of batch 3).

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

# Batch 2: q41–q100

**Why.** On the 39 questions of batch 1, gaps of a few points in NDCG@10 could not be told
apart from noise (README, Evaluation), so the set is extended to about 100 questions.

**How the topics were chosen.** Not by hand. Whoever picks topics can lean, without meaning
to, towards what the system finds or misses, and by now the drafting model had seen the
system's results on batch 1. The pages to write for were drawn at random by
`scripts/draw_targets.py` (seed 20261206) from the 444 pages its rules allow: guide pages
under concepts, tasks, tutorials, setup and reference, without landing pages, generated
reference, or pages that already answer a batch-1 question. Quotas, fixed before the draw,
bring every type to about 20: term 11, howto 6, paraphrase 12, identifier 16, troubleshoot
15. Pages were taken in drawn order; each got one question that it answers, of a type that
suits it, preferring types with more quota left. A page was skipped only when no type with
quota left suited it or it repeated a need already asked: 63 pages were looked at and 3
skipped. `draw-batch2.md` lists the outcome for each.

**How the labels were made.** As in batch 1: drafted by the model from the drawn page, page
titles, the folder structure and the pages the drawn page links to, without running
bodycraft. The drawn page is graded 2 in its question. Review follows the rules above.

**Review record.** Reviewed by the repository owner on 2026-12-07. All 60 questions were
confirmed, with every drafted judgement accepted unchanged, including the five questions
that list only the drawn page. As for batch 1, the labels are the drafting model's reading
of the pages as checked by one person. The confirmed labels were then frozen and dealt into
the halves once with `bodycraft split --extend split.json` (`split-2.json`, seed
20261207), which kept every batch-1 question in the half it was in. q66 and q88 overlap
(cloning a volume, and a new volume that starts with data), so they were kept in one half.

## q41 · identifier · [x] confirmed
Pod 的 restartPolicy 可以设成哪几种值，各有什么区别？
- 2 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期
- 1 reference/kubernetes-api/workload-resources/pod-v1.md Pod
- 1 concepts/workloads/controllers/job.md Job
- 1 concepts/architecture/self-healing.md Kubernetes 自我修复

## q42 · identifier · [x] confirmed
怎么用 CertificateSigningRequest 给新用户签发访问集群的客户端证书？
- 2 tasks/tls/certificate-issue-client-csr.md 使用 CertificateSigningRequest 为 Kubernetes API 客户端颁发证书
- 1 reference/access-authn-authz/certificate-signing-requests.md 证书和证书签名请求
- 1 reference/access-authn-authz/authentication.md 用户认证
- 1 tasks/tls/managing-tls-in-a-cluster.md 管理集群中的 TLS 认证

## q43 · troubleshoot · [x] confirmed
kubeadm init 执行到一半失败了，想把这台机器恢复干净再重来，怎么做？
- 2 reference/setup-tools/kubeadm/kubeadm-reset.md kubeadm reset
- 1 reference/setup-tools/kubeadm/kubeadm-reset-phase.md kubeadm reset phase
- 1 setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md 对 kubeadm 进行故障排查
- 1 setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md 使用 kubeadm 创建集群

## q44 · identifier · [x] confirmed
kubectl create、kubectl expose 这类指令式命令，怎么用来创建、更新和删除对象？
- 2 tasks/manage-kubernetes-objects/imperative-command.md 使用指令式命令管理 Kubernetes 对象
- 1 concepts/overview/working-with-objects/object-management.md Kubernetes 对象管理
- 1 reference/kubectl/generated/kubectl_create/_index.md kubectl create
- 1 reference/kubectl/generated/kubectl_expose/_index.md kubectl expose

## q45 · troubleshoot · [x] confirmed
持久卷底层的存储出了故障，Kubernetes 能发现并报告出来吗？
- 2 concepts/storage/volume-health-monitoring.md 卷健康监测

## q46 · troubleshoot · [x] confirmed
有台节点突然宕机了，上面运行的 Pod 会被自动转移到别的节点吗？
- 2 concepts/architecture/self-healing.md Kubernetes 自我修复
- 1 concepts/architecture/nodes.md 节点
- 1 concepts/cluster-administration/node-shutdown.md 节点关闭
- 1 concepts/scheduling-eviction/taint-and-toleration.md 污点和容忍度

## q47 · identifier · [x] confirmed
控制平面组件的 --emulated-version 参数是做什么用的？
- 2 concepts/cluster-administration/compatibility-version.md Kubernetes 控制平面组件的兼容版本
- 1 reference/command-line-tools-reference/kube-apiserver.md kube-apiserver

## q48 · identifier · [x] confirmed
怎么用 LimitRange 给命名空间里的容器设置 CPU 的 min 和 max？
- 2 tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md 为命名空间配置 CPU 最小和最大约束
- 2 concepts/policy/limit-range.md 限制范围（LimitRange）
- 1 tasks/administer-cluster/manage-resources/memory-constraint-namespace.md 配置命名空间的最小和最大内存约束
- 1 tasks/administer-cluster/manage-resources/cpu-default-namespace.md 为命名空间配置默认的 CPU 请求和限制
- 1 reference/kubernetes-api/policy-resources/limit-range-v1.md LimitRange

## q49 · troubleshoot · [x] confirmed
StatefulSet 里有个 Pod 一直起不来，后面的 Pod 也都没有创建，怎么排查？
- 2 tasks/debug/debug-application/debug-statefulset.md 调试 StatefulSet
- 2 concepts/workloads/controllers/statefulset.md StatefulSet
- 1 tasks/debug/debug-application/debug-pods.md 调试 Pod
- 1 tasks/run-application/force-delete-stateful-set-pod.md 强制删除 StatefulSet 中的 Pod

## q50 · paraphrase · [x] confirmed
想让同一个应用的几个副本分散到不同的可用区，别全挤在一处，怎么配置？
- 2 concepts/scheduling-eviction/topology-spread-constraints.md Pod 拓扑分布约束
- 1 concepts/scheduling-eviction/assign-pod-node.md 将 Pod 指派给节点
- 1 setup/best-practices/multiple-zones.md 运行于多可用区环境

## q51 · troubleshoot · [x] confirmed
改了 ConfigMap 里的 Redis 配置，可 Redis 用的还是旧配置，怎么回事？
- 2 tutorials/configuration/configure-redis-using-configmap.md 使用 ConfigMap 来配置 Redis
- 2 tutorials/configuration/updating-configuration-via-a-configmap.md 通过 ConfigMap 更新配置
- 1 tasks/configure-pod-container/configure-pod-configmap.md 配置 Pod 使用 ConfigMap
- 1 concepts/configuration/configmap.md ConfigMap

## q52 · identifier · [x] confirmed
kubectl get pods -l 的标签选择算符怎么写，比如选出 environment 为 production 或 qa 的 Pod？
- 2 concepts/overview/working-with-objects/labels.md 标签和选择算符
- 1 reference/kubectl/generated/kubectl_get/_index.md kubectl get
- 1 reference/kubectl/quick-reference.md kubectl 快速参考

## q53 · paraphrase · [x] confirmed
想监控每个控制平面组件自己是否健康，有没有现成的指标可以直接用？
- 2 reference/instrumentation/slis.md Kubernetes 组件 SLI 指标
- 1 concepts/cluster-administration/system-metrics.md Kubernetes 系统组件指标
- 1 reference/using-api/health-checks.md Kubernetes API 健康端点

## q54 · term · [x] confirmed
什么是卷的绑定挂载选项，有什么用？
- 2 tasks/configure-pod-container/configure-bind-mount-options.md 为卷挂载设置绑定挂载选项
- 1 concepts/storage/volumes.md 卷

## q55 · howto · [x] confirmed
怎么用 Cilium 给集群提供网络策略支持？
- 2 tasks/administer-cluster/network-policy-provider/cilium-network-policy.md 使用 Cilium 提供 NetworkPolicy
- 1 concepts/services-networking/network-policies.md 网络策略
- 1 tasks/administer-cluster/declare-network-policy.md 声明网络策略

## q56 · identifier · [x] confirmed
ip-masq-agent 是做什么的，怎么配置它？
- 2 tasks/administer-cluster/ip-masq-agent.md IP Masquerade Agent 用户指南

## q57 · troubleshoot · [x] confirmed
用 YAML 文件创建 Secret 时报 base64 解码错误，是哪里写错了？
- 2 tasks/configmap-secret/managing-secret-using-config-file.md 使用配置文件管理 Secret
- 1 concepts/configuration/secret.md Secret
- 1 tasks/configmap-secret/managing-secret-using-kubectl.md 使用 kubectl 管理 Secret

## q58 · paraphrase · [x] confirmed
想给集群加一套自己的 API，又不想用 CRD，还有别的办法吗？
- 2 tasks/extend-kubernetes/setup-extension-api-server.md 安装一个扩展的 API server
- 2 concepts/extend-kubernetes/api-extension/apiserver-aggregation.md Kubernetes API 聚合层
- 2 concepts/extend-kubernetes/api-extension/custom-resources.md 定制资源
- 1 tasks/extend-kubernetes/configure-aggregation-layer.md 配置聚合层

## q59 · term · [x] confirmed
调度器性能调优里说的节点打分阈值是什么意思？
- 2 concepts/scheduling-eviction/scheduler-perf-tuning.md 调度器性能调优
- 1 concepts/scheduling-eviction/kube-scheduler.md Kubernetes 调度器
- 1 reference/config-api/kube-scheduler-config.v1.md kube-scheduler 配置 (v1)

## q60 · troubleshoot · [x] confirmed
集群里的 DNS 查询延迟很高，还时不时超时，有什么办法改善？
- 2 tasks/administer-cluster/nodelocaldns.md 在 Kubernetes 集群中使用 NodeLocal DNSCache
- 1 tasks/administer-cluster/dns-debugging-resolution.md 调试 DNS 问题
- 1 tasks/administer-cluster/dns-horizontal-autoscaling.md 自动扩缩集群 DNS 服务

## q61 · identifier · [x] confirmed
kube-proxy 的 iptables 模式和 IPVS 模式有什么区别？
- 2 reference/networking/virtual-ips.md 虚拟 IP 和服务代理
- 1 reference/command-line-tools-reference/kube-proxy.md kube-proxy
- 1 reference/config-api/kube-proxy-config.v1alpha1.md kube-proxy 配置 (v1alpha1)

## q62 · paraphrase · [x] confirmed
一组 Pod 之间通信很频繁，想让它们一起调度到同一个机架上，能做到吗？
- 2 concepts/workloads/workload-api/topology-aware-scheduling.md 拓扑感知工作负载调度
- 2 concepts/scheduling-eviction/topology-aware-scheduling.md 拓扑感知的工作负载调度
- 1 concepts/scheduling-eviction/gang-scheduling.md 编组调度（Gang Scheduling）
- 1 concepts/scheduling-eviction/podgroup-scheduling.md PodGroup 调度

## q63 · howto · [x] confirmed
怎么给整个集群的 Pod 安全标准设一个默认级别，同时豁免某些命名空间？
- 2 tasks/configure-pod-container/enforce-standards-admission-controller.md 通过配置内置准入控制器实施 Pod 安全标准
- 1 concepts/security/pod-security-admission.md Pod 安全性准入
- 1 concepts/security/pod-security-standards.md Pod 安全性标准
- 1 tasks/configure-pod-container/enforce-standards-namespace-labels.md 使用名字空间标签来实施 Pod 安全性标准

## q64 · paraphrase · [x] confirmed
集群里既有 Linux 机器也有 Windows 机器，怎么保证 Windows 程序不会被分到 Linux 机器上？
- 2 concepts/windows/user-guide.md 在 Kubernetes 中运行 Windows 容器的指南
- 1 concepts/scheduling-eviction/assign-pod-node.md 将 Pod 指派给节点
- 1 concepts/scheduling-eviction/taint-and-toleration.md 污点和容忍度
- 1 concepts/containers/runtime-class.md 容器运行时类（Runtime Class）

## q65 · term · [x] confirmed
kubelet 的 CPU 管理策略 none 和 static 有什么区别？
- 2 tasks/administer-cluster/cpu-management-policies.md 控制节点上的 CPU 管理策略
- 1 concepts/policy/node-resource-managers.md 节点资源管理器
- 1 concepts/resource-management/resource-managers.md 资源管理器
- 1 tasks/administer-cluster/topology-manager.md 控制节点上的拓扑管理策略

## q66 · identifier · [x] confirmed
PVC 的 dataSource 字段怎么用来克隆一个已有的卷？
- 2 concepts/storage/volume-pvc-datasource.md CSI 卷克隆
- 1 concepts/storage/persistent-volumes.md 持久卷
- 1 concepts/storage/volume-populators-and-data-sources.md 卷填充器（Populator）与数据源
- 1 concepts/storage/volume-snapshots.md 卷快照

## q67 · troubleshoot · [x] confirmed
给 Service 手动指定 ClusterIP 时提示这个 IP 已经被占用，怎么避免这种冲突？
- 2 concepts/services-networking/cluster-ip-allocation.md Service ClusterIP 分配
- 2 reference/networking/virtual-ips.md 虚拟 IP 和服务代理
- 1 concepts/services-networking/service.md 服务（Service）

## q68 · term · [x] confirmed
Windows 节点上的 Secret 数据是怎么存放的，有什么安全隐患？
- 2 concepts/security/windows-security.md Windows 节点的安全性

## q69 · identifier · [x] confirmed
怎么手动给一个 ServiceAccount 创建长期有效的 API 令牌 Secret？
- 2 reference/access-authn-authz/service-accounts-admin.md 管理服务账号
- 2 tasks/configure-pod-container/configure-service-account.md 为 Pod 配置服务账号
- 1 concepts/security/service-accounts.md 服务账号
- 1 concepts/configuration/secret.md Secret

## q70 · troubleshoot · [x] confirmed
应用部署好了但运行不正常，先用哪些 kubectl 命令查看 Pod 和节点的情况？
- 2 tutorials/kubernetes-basics/explore/explore-intro.md 查看 Pod 和节点
- 1 tasks/debug/debug-application/debug-pods.md 调试 Pod
- 1 tasks/debug/debug-application/debug-running-pod.md 调试运行中的 Pod

## q71 · paraphrase · [x] confirmed
应用的配置是放进 ConfigMap 好，还是干脆自己定义一种新的资源类型？
- 2 concepts/extend-kubernetes/api-extension/custom-resources.md 定制资源
- 1 concepts/configuration/configmap.md ConfigMap
- 1 tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md 使用 CustomResourceDefinition 扩展 Kubernetes API

## q72 · term · [x] confirmed
安全的 sysctl 和非安全的 sysctl 有什么区别？
- 2 tasks/administer-cluster/sysctl-cluster.md 在 Kubernetes 集群中使用 sysctl
- 1 concepts/security/pod-security-standards.md Pod 安全性标准

## q73 · paraphrase · [x] confirmed
前端程序要调用后端的接口，在集群里该怎么让它找到并连上后端？
- 2 tasks/access-application-cluster/connecting-frontend-backend.md 使用 Service 把前端连接到后端
- 1 concepts/services-networking/service.md 服务（Service）
- 1 concepts/services-networking/dns-pod-service.md Service 与 Pod 的 DNS
- 1 tutorials/services/connect-applications-service.md 使用 Service 连接到应用

## q74 · identifier · [x] confirmed
kubectl debug node 怎么用来进入节点排查问题？
- 2 tasks/debug/debug-cluster/kubectl-node-debug.md 用 Kubectl 调试 Kubernetes 节点
- 1 reference/kubectl/generated/kubectl_debug/_index.md kubectl debug
- 1 tasks/debug/debug-application/debug-running-pod.md 调试运行中的 Pod
- 1 tasks/debug/debug-cluster/_index.md 集群故障排查

## q75 · troubleshoot · [x] confirmed
升级 Kubernetes 之后，原来的 YAML 报错说找不到对应的 API 版本，怎么办？
- 2 reference/using-api/deprecation-guide.md 已弃用 API 的迁移指南
- 1 reference/deprecation-policy.md Kubernetes 弃用策略
- 1 tasks/tools/included/kubectl-convert-overview.md kubectl-convert 概述
- 1 tasks/administer-cluster/cluster-upgrade.md 升级集群

## q76 · howto · [x] confirmed
怎么在 Kubernetes 上部署一个 ZooKeeper 集群？
- 2 tutorials/stateful-application/zookeeper.md 运行 ZooKeeper，一个分布式协调系统
- 1 concepts/workloads/controllers/statefulset.md StatefulSet
- 1 tutorials/stateful-application/basic-stateful-set.md StatefulSet 基础

## q77 · term · [x] confirmed
混合版本代理是什么，解决什么问题？
- 2 concepts/architecture/mixed-version-proxy.md 混合版本代理

## q78 · identifier · [x] confirmed
怎么用 GMSACredentialSpec 给 Windows Pod 配置组管理的服务账号（GMSA）？
- 2 tasks/configure-pod-container/configure-gmsa.md 为 Windows Pod 和容器配置 GMSA
- 1 concepts/windows/user-guide.md 在 Kubernetes 中运行 Windows 容器的指南

## q79 · troubleshoot · [x] confirmed
Pod 里的程序读到的主机名不是完整域名（FQDN），怎么让它返回 FQDN？
- 2 concepts/workloads/pods/pod-hostname.md Pod 主机名
- 2 concepts/services-networking/dns-pod-service.md Service 与 Pod 的 DNS

## q80 · paraphrase · [x] confirmed
集群里的服务之间想用 HTTPS 通信，证书能让 Kubernetes 帮忙签发吗？
- 2 tasks/tls/managing-tls-in-a-cluster.md 管理集群中的 TLS 认证
- 1 reference/access-authn-authz/certificate-signing-requests.md 证书和证书签名请求

## q81 · term · [x] confirmed
Kubernetes 里有哪几种代理，kubectl proxy 和 kube-proxy 有什么不同？
- 2 concepts/cluster-administration/proxies.md Kubernetes 中的代理
- 1 tasks/access-application-cluster/access-cluster.md 访问集群
- 1 tasks/access-application-cluster/access-cluster-services.md 访问集群上运行的服务
- 1 reference/networking/virtual-ips.md 虚拟 IP 和服务代理

## q82 · troubleshoot · [x] confirmed
kubectl 连不上集群，一直报连接被拒绝或者超时，怎么排查？
- 2 tasks/debug/debug-cluster/troubleshoot-kubectl.md kubectl 故障排查
- 1 concepts/configuration/organize-cluster-access-kubeconfig.md 使用 kubeconfig 文件组织集群访问
- 1 tasks/access-application-cluster/configure-access-multiple-clusters.md 配置对多集群的访问

## q83 · identifier · [x] confirmed
Pod 里的 ephemeral 卷（通用临时卷）怎么用，它和 emptyDir 有什么不同？
- 2 concepts/storage/ephemeral-volumes.md 临时卷
- 1 concepts/storage/volumes.md 卷
- 1 concepts/storage/ephemeral-storage.md 本地临时存储

## q84 · paraphrase · [x] confirmed
跑低延迟的计算任务时，想让分到的 CPU 和加速卡都在同一个 NUMA 节点上，kubelet 能做到吗？
- 2 tasks/administer-cluster/topology-manager.md 控制节点上的拓扑管理策略
- 1 tasks/administer-cluster/cpu-management-policies.md 控制节点上的 CPU 管理策略
- 1 tasks/administer-cluster/memory-manager.md 控制节点上的内存管理策略
- 1 concepts/resource-management/resource-managers.md 资源管理器

## q85 · identifier · [x] confirmed
怎么用 telepresence 把集群里服务的流量转到本机，在本地调试？
- 2 tasks/debug/debug-cluster/local-debugging.md 使用 telepresence 在本地开发和调试服务

## q86 · term · [x] confirmed
kubeadm init 的各个阶段（phase）是什么，能不能只执行其中一部分？
- 2 reference/setup-tools/kubeadm/kubeadm-init-phase.md kubeadm init phase
- 2 reference/setup-tools/kubeadm/kubeadm-init.md kubeadm init

## q87 · troubleshoot · [x] confirmed
Pod 里的程序调用 Kubernetes API 被拒绝了，要怎么给它配一个有权限的身份？
- 2 tasks/configure-pod-container/configure-service-account.md 为 Pod 配置服务账号
- 2 reference/access-authn-authz/rbac.md 使用 RBAC 鉴权
- 1 concepts/security/service-accounts.md 服务账号
- 1 reference/access-authn-authz/service-accounts-admin.md 管理服务账号

## q88 · paraphrase · [x] confirmed
新建的 PVC 能不能一创建出来就带着现成的数据，而不是一块空盘？
- 2 concepts/storage/volume-populators-and-data-sources.md 卷填充器（Populator）与数据源
- 1 concepts/storage/volume-pvc-datasource.md CSI 卷克隆
- 1 concepts/storage/volume-snapshots.md 卷快照
- 1 concepts/storage/persistent-volumes.md 持久卷

## q89 · term · [x] confirmed
节点上可以开启交换内存（swap）吗，开了有什么风险？
- 2 concepts/cluster-administration/swap-memory-management.md 交换内存管理
- 1 tutorials/cluster-management/provision-swap-memory.md 在 Kubernetes 节点上配置交换内存
- 1 reference/node/swap-behavior.md Linux 节点的交换（Swap）行为

## q90 · howto · [x] confirmed
节点上装了 Kubernetes 不认识的特殊硬件，怎么把它作为资源发布出来，让 Pod 可以申请？
- 2 tasks/administer-cluster/extended-resource-node.md 为节点发布扩展资源
- 1 tasks/configure-pod-container/extended-resource.md 为容器分派扩展资源
- 1 concepts/configuration/manage-resources-containers.md 为 Pod 和容器管理资源
- 1 concepts/extend-kubernetes/compute-storage-net/device-plugins.md 设备插件

## q91 · identifier · [x] confirmed
用 kubectl scale 扩缩 StatefulSet 时，Pod 按什么顺序创建和删除？
- 2 tutorials/stateful-application/basic-stateful-set.md StatefulSet 基础
- 2 concepts/workloads/controllers/statefulset.md StatefulSet
- 1 reference/kubectl/generated/kubectl_scale/_index.md kubectl scale
- 1 tasks/run-application/scale-stateful-set.md 扩缩 StatefulSet

## q92 · troubleshoot · [x] confirmed
Pod 状态一直显示 Init:0/2，卡在初始化阶段，怎么排查？
- 2 tasks/debug/debug-application/debug-init-containers.md 调试 Init 容器
- 1 concepts/workloads/pods/init-containers.md Init 容器
- 1 tasks/debug/debug-application/debug-pods.md 调试 Pod

## q93 · paraphrase · [x] confirmed
Secret 存在 etcd 里是不是明文，能不能用云厂商的密钥服务来加密？
- 2 tasks/administer-cluster/kms-provider.md 使用 KMS 驱动进行数据加密
- 2 tasks/administer-cluster/encrypt-data.md 静态加密机密数据
- 1 concepts/security/secrets-good-practices.md Kubernetes Secret 良好实践
- 1 concepts/configuration/secret.md Secret

## q94 · term · [x] confirmed
Kubernetes 的控制面和工作节点各自要用到哪些端口和协议？
- 2 reference/networking/ports-and-protocols.md 端口和协议
- 1 setup/production-environment/tools/kubeadm/install-kubeadm.md 安装 kubeadm

## q95 · howto · [x] confirmed
怎么限制容器里的程序只能使用必要的系统调用？
- 2 tutorials/security/seccomp.md 使用 seccomp 限制容器的系统调用
- 1 tasks/configure-pod-container/security-context.md 为 Pod 或容器配置安全上下文
- 1 concepts/security/linux-kernel-security-constraints.md 针对 Pod 和容器的 Linux 内核安全约束

## q96 · identifier · [x] confirmed
LimitRange 的 default 和 defaultRequest 怎么写，才能给没声明资源的容器设上默认的 CPU 请求和限制？
- 2 tasks/administer-cluster/manage-resources/cpu-default-namespace.md 为命名空间配置默认的 CPU 请求和限制
- 2 concepts/policy/limit-range.md 限制范围（LimitRange）
- 1 tasks/administer-cluster/manage-resources/memory-default-namespace.md 为命名空间配置默认的内存请求和限制
- 1 reference/kubernetes-api/policy-resources/limit-range-v1.md LimitRange

## q97 · paraphrase · [x] confirmed
控制器跑了多个副本，怎么保证同一时刻只有一个副本在真正干活？
- 2 concepts/architecture/leases.md 租约（Lease）
- 1 concepts/cluster-administration/coordinated-leader-election.md 协调领导者选举
- 1 reference/kubernetes-api/cluster-resources/lease-v1.md Lease

## q98 · howto · [x] confirmed
怎么让一个 Job 的多个 Pod 从同一个任务队列里取活，并行处理？
- 2 tasks/job/fine-parallel-processing-work-queue.md 使用工作队列进行精细的并行处理
- 2 tasks/job/coarse-parallel-processing-work-queue.md 使用工作队列进行粗粒度并行处理
- 1 concepts/workloads/controllers/job.md Job

## q99 · troubleshoot · [x] confirmed
Pod 被别的 Pod 抢占后赶走了，这是什么机制，怎么避免？
- 2 concepts/scheduling-eviction/pod-priority-preemption.md Pod 优先级和抢占
- 1 reference/glossary/preemption.md 抢占（Preemption）

## q100 · term · [x] confirmed
编组调度（Gang Scheduling）是什么？
- 2 concepts/scheduling-eviction/gang-scheduling.md 编组调度（Gang Scheduling）
- 1 concepts/scheduling-eviction/podgroup-scheduling.md PodGroup 调度
- 1 concepts/workloads/podgroup-api/_index.md PodGroup API

# Batch 3: q101–q160

**Why.** By the time batch 3 was written, the 49 held-out questions had been reported on six
times, so later comparisons on them are no longer a clean test. Batch 3 is a fresh test set:
every confirmed batch-3 question goes into the held-out half and is evaluated on its own, to
replicate findings fixed in the README before its pages were drawn (README, "Batch 3").

**How the topics were chosen.** As for batch 2, by `scripts/draw_targets.py`, here with seed
20261209, run once on this file as it stood with 100 questions; 376 pages could be drawn.
Quotas, fixed before the draw: 12 of each type. Pages were taken in drawn order; each got one
question that it answers, of a type that suits it, preferring types with more quota left.
Troubleshoot had the most quota left for much of the draw, but few of the pages drawn then
suited a question that starts from a symptom, so those got another type. A page was skipped
only when it repeated a need already asked: 62 pages were looked at and 2 skipped.
`draw-batch3.md` lists the outcome for each.

**How the labels were made.** As for batch 2: drafted by the model from the drawn page, page
titles, the folder structure and the pages the drawn page links to, without running
bodycraft. The drawn page is graded 2 in its question. Pages that pull the drawn page in
(the kubectl install pages include the verification and bash-completion files) are graded
as a reader sees them, so they are graded 2 too. Review follows the rules above, and a
question dropped in review is not replaced, so the review cannot steer which pages the
batch covers.

**Review record.** Reviewed by the repository owner on 2026-12-09. 58 of the 60 questions
were confirmed, with every drafted judgement accepted unchanged, including the included-page
grades in q108 and q136 and the three questions that list only the drawn page. q142 and q144
were left unconfirmed; as the rules say, they are not evaluated and were not replaced, so
batch 3 covers 58 drawn pages. As for batches 1 and 2, the labels are the drafting model's
reading of the pages as checked by one person. The confirmed labels were then frozen and
every batch-3 question was put in the held-out half with `bodycraft split --extend
split-2.json --into heldout` (`split-3.json`), which kept every earlier question in the half
it was in.

## q101 · term · [x] confirmed
什么是存储类（StorageClass），动态制备持久卷时它起什么作用？
- 2 concepts/storage/storage-classes.md 存储类（StorageClass）
- 2 concepts/storage/dynamic-provisioning.md 动态卷制备
- 1 concepts/storage/persistent-volumes.md 持久卷
- 1 reference/glossary/storage-class.md StorageClass

## q102 · howto · [x] confirmed
怎么彻底删除一个 StatefulSet，连同它的 Pod 和持久卷一起清理掉？
- 2 tasks/run-application/delete-stateful-set.md 删除 StatefulSet
- 1 concepts/workloads/controllers/statefulset.md StatefulSet

## q103 · paraphrase · [x] confirmed
我发给集群的请求，Kubernetes 是靠什么来决定放行还是拒绝的？
- 2 reference/access-authn-authz/authorization.md 鉴权
- 1 concepts/security/controlling-access.md Kubernetes API 访问控制
- 1 reference/access-authn-authz/rbac.md 使用 RBAC 鉴权

## q104 · identifier · [x] confirmed
用 kubeadm 搭集群时，怎么用 KubeletConfiguration 统一配置所有节点上的 kubelet，又给个别节点单独设参数？
- 2 setup/production-environment/tools/kubeadm/kubelet-integration.md 使用 kubeadm 配置集群中的每个 kubelet
- 1 setup/production-environment/tools/kubeadm/control-plane-flags.md 使用 kubeadm API 定制组件
- 1 tasks/administer-cluster/kubeadm/kubeadm-reconfigure.md 重新配置 kubeadm 集群
- 1 tasks/administer-cluster/kubelet-config-file.md 通过配置文件设置 kubelet 参数
- 1 reference/config-api/kubelet-config.v1beta1.md Kubelet 配置 (v1beta1)

## q105 · troubleshoot · [x] confirmed
升级 Kubernetes 以后，监控里原来用的某个组件指标不见了，怎么把它找回来？
- 2 concepts/cluster-administration/system-metrics.md Kubernetes 系统组件指标
- 1 reference/deprecation-policy.md Kubernetes 弃用策略

## q106 · howto · [x] confirmed
怎么让一个 Pod 里的部分容器独占 CPU 和内存，其余容器共用 Pod 里剩下的资源？
- 2 tutorials/cluster-management/use-pod-level-resource-managers.md 使用 Pod 级资源与 kubelet 资源管理器
- 1 concepts/resource-management/pod-level-resource-managers.md Pod 级资源管理器
- 1 tasks/configure-pod-container/assign-pod-level-resources.md 分配 Pod 级别 CPU 和内存资源
- 1 tasks/administer-cluster/topology-manager.md 控制节点上的拓扑管理策略
- 1 tasks/administer-cluster/cpu-management-policies.md 控制节点上的 CPU 管理策略
- 1 tasks/administer-cluster/memory-manager.md 控制节点上的内存管理策略

## q107 · term · [x] confirmed
Operator 模式是什么，它和定制资源、控制器是什么关系？
- 2 concepts/extend-kubernetes/operator.md Operator 模式
- 1 reference/glossary/operator-pattern.md Operator 模式
- 1 concepts/extend-kubernetes/api-extension/custom-resources.md 定制资源
- 1 concepts/architecture/controller.md 控制器

## q108 · troubleshoot · [x] confirmed
运行 kubectl 时报“找不到身份验证提供商”（No Auth Provider Found），该怎么处理？
- 2 tasks/tools/included/verify-kubectl.md 验证 kubectl 的安装效果
- 2 tasks/tools/install-kubectl-linux.md 在 Linux 系统中安装并设置 kubectl
- 2 tasks/tools/install-kubectl-macos.md 在 macOS 系统上安装和设置 kubectl
- 2 tasks/tools/install-kubectl-windows.md 在 Windows 上安装 kubectl

## q109 · paraphrase · [x] confirmed
想让调度器尽量把 Pod 塞满少数几台节点，好空出整台机器来省钱，该怎么配置？
- 2 concepts/scheduling-eviction/resource-bin-packing.md 资源装箱
- 1 reference/scheduling/config.md 调度器配置

## q110 · identifier · [x] confirmed
怎么用 kubeadm init phase certs etcd-ca 和 kubeadm init phase etcd local 搭一个三成员的外部 etcd 集群？
- 2 setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md 使用 kubeadm 创建一个高可用 etcd 集群
- 1 setup/production-environment/tools/kubeadm/ha-topology.md 高可用拓扑选项
- 1 setup/production-environment/tools/kubeadm/high-availability.md 利用 kubeadm 创建高可用集群
- 1 reference/setup-tools/kubeadm/kubeadm-init-phase.md kubeadm init phase

## q111 · howto · [x] confirmed
怎么限制一个命名空间里最多只能运行多少个 Pod？
- 2 tasks/administer-cluster/manage-resources/quota-pod-namespace.md 配置命名空间下 Pod 配额
- 2 concepts/policy/resource-quotas.md 资源配额
- 1 tasks/administer-cluster/quota-api-object.md 配置 API 对象配额

## q112 · paraphrase · [x] confirmed
怎么防止某个团队在自己的命名空间里申请过多的存储空间？
- 2 tasks/administer-cluster/limit-storage-consumption.md 限制存储使用量
- 2 concepts/policy/resource-quotas.md 资源配额
- 1 concepts/policy/limit-range.md 限制范围（LimitRange）

## q113 · identifier · [x] confirmed
kubeadm init 的 --control-plane-endpoint 参数是做什么的，什么时候必须设置它？
- 2 setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md 使用 kubeadm 创建集群
- 1 setup/production-environment/tools/kubeadm/high-availability.md 利用 kubeadm 创建高可用集群
- 1 reference/setup-tools/kubeadm/kubeadm-init.md kubeadm init

## q114 · term · [x] confirmed
Kubelet Pods API 是什么，节点上的组件为什么要用它，而不是去问 API 服务器？
- 2 reference/node/kubelet-pods-api.md Kubelet Pods API

## q115 · troubleshoot · [x] confirmed
kubectl describe node 里出现了 MaintenancePlanned 或 DrainInProgress 这样的状况，代表什么意思？
- 2 reference/node/node-lifecycle-conditions.md
- 1 tasks/administer-cluster/safely-drain-node.md 安全地清空一个节点

## q116 · identifier · [x] confirmed
emptyDir 卷的 mode 字段怎么用来设置卷目录的权限？
- 2 tasks/configure-pod-container/configure-emptydir-volume-mode.md 在 emptyDir 卷上设置权限
- 1 concepts/storage/volumes.md 卷

## q117 · howto · [x] confirmed
手上有好几个集群，怎么让 kubectl 在它们之间方便地切换？
- 2 tasks/access-application-cluster/configure-access-multiple-clusters.md 配置对多集群的访问
- 1 concepts/configuration/organize-cluster-access-kubeconfig.md 使用 kubeconfig 文件组织集群访问
- 1 reference/kubectl/quick-reference.md kubectl 快速参考

## q118 · paraphrase · [x] confirmed
节点开了交换分区，挂进 Pod 的 Secret 会不会被换出、写到磁盘上？
- 2 concepts/security/linux-security.md Linux 节点的安全性
- 2 concepts/cluster-administration/swap-memory-management.md 交换内存管理
- 1 concepts/configuration/secret.md Secret

## q119 · term · [x] confirmed
RBAC 里有哪些可能导致权限提升（提权）的风险？
- 2 concepts/security/rbac-good-practices.md 基于角色的访问控制良好实践
- 1 reference/access-authn-authz/rbac.md 使用 RBAC 鉴权
- 1 reference/access-authn-authz/authorization.md 鉴权

## q120 · identifier · [x] confirmed
怎么用 ResourceClaimTemplate 给 Pod 申请一块 GPU 之类的设备？
- 2 tasks/configure-pod-container/assign-resources/allocate-devices-dra.md 使用 DRA 为工作负载分配设备
- 1 concepts/resource-management/dynamic-resource-allocation/_index.md 动态资源分配
- 1 concepts/resource-management/dynamic-resource-allocation/dra-api.md DRA API 对象
- 1 tutorials/cluster-management/install-use-dra.md 安装驱动并使用 DRA 来分配设备

## q121 · troubleshoot · [x] confirmed
节点上 kubelet 的客户端证书快到期了，怎么让它自动轮换，免得节点因为证书过期掉线？
- 2 tasks/tls/certificate-rotation.md 为 kubelet 配置证书轮换
- 1 reference/access-authn-authz/kubelet-tls-bootstrapping.md TLS 启动引导
- 1 tasks/administer-cluster/kubeadm/kubeadm-certs.md 使用 kubeadm 进行证书管理
- 1 setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md 对 kubeadm 进行故障排查

## q122 · term · [x] confirmed
Metrics API 和 Metrics Server 是什么，kubectl top 和 HPA 用的资源数据是从哪来的？
- 2 tasks/debug/debug-cluster/resource-metrics-pipeline.md 资源指标管道
- 1 tasks/debug/debug-cluster/resource-usage-monitoring.md 资源监控工具
- 1 concepts/workloads/autoscaling/horizontal-pod-autoscale.md Pod 水平自动扩缩

## q123 · howto · [x] confirmed
怎么把用户名和密码放进 Secret，再以环境变量或文件的形式交给容器使用？
- 2 tasks/inject-data-application/distribute-credentials-secure.md 使用 Secret 安全地分发凭据
- 2 concepts/configuration/secret.md Secret
- 1 tasks/configmap-secret/managing-secret-using-kubectl.md 使用 kubectl 管理 Secret

## q124 · paraphrase · [x] confirmed
YAML 里 CPU 写 0.5 和写 500m 一样吗？内存写 128M 和 128Mi 差多少？
- 2 concepts/configuration/manage-resources-containers.md 为 Pod 和容器管理资源
- 1 reference/kubernetes-api/common-definitions/quantity.md Quantity
- 1 tasks/configure-pod-container/assign-cpu-resource.md 为容器和 Pods 分配 CPU 资源
- 1 tasks/configure-pod-container/assign-memory-resource.md 为容器和 Pod 分配内存资源

## q125 · identifier · [x] confirmed
怎么用 kubectl get pods 的 jsonpath 输出，列出集群里所有容器正在用的镜像？
- 2 tasks/access-application-cluster/list-all-running-container-images.md 列出集群中所有运行容器的镜像
- 1 reference/kubectl/jsonpath.md JSONPath 支持
- 1 reference/kubectl/quick-reference.md kubectl 快速参考

## q126 · term · [x] confirmed
kubeadm 默认把证书、kubeconfig 文件和静态 Pod 清单放在哪些目录？
- 2 reference/setup-tools/kubeadm/implementation-details.md 实现细节
- 1 setup/best-practices/certificates.md PKI 证书和要求
- 1 tasks/administer-cluster/kubeadm/kubeadm-certs.md 使用 kubeadm 进行证书管理

## q127 · paraphrase · [x] confirmed
集群搭好以后还缺网络、DNS、图形界面这些功能，有哪些现成的扩展组件可以装？
- 2 concepts/cluster-administration/addons.md 安装扩展（Addon）
- 1 concepts/cluster-administration/networking.md 集群网络系统
- 1 tasks/access-application-cluster/web-ui-dashboard.md 部署和访问 Kubernetes 仪表板（Dashboard）

## q128 · howto · [x] confirmed
用 kubeadm 把新节点加入集群时，怎么确保它连上的是真正的控制面，而不是冒充的服务器？
- 2 reference/setup-tools/kubeadm/kubeadm-join.md kubeadm join
- 1 reference/access-authn-authz/bootstrap-tokens.md 使用启动引导令牌（Bootstrap Tokens）认证
- 1 tasks/administer-cluster/kubeadm/adding-linux-nodes.md 添加 Linux 工作节点
- 1 setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md 使用 kubeadm 创建集群

## q129 · howto · [x] confirmed
怎么在集群里部署 Konnectivity 服务，让 API 服务器通过它访问节点？
- 2 tasks/extend-kubernetes/setup-konnectivity.md 设置 Konnectivity 服务
- 1 concepts/architecture/control-plane-node-communication.md 节点与控制面之间的通信

## q130 · identifier · [x] confirmed
怎么给 resourceclaims/status 子资源配置 RBAC，让 DRA 驱动只能更新自己所在节点上的申领状态？
- 2 concepts/security/hardening-guide/dynamic-resource-allocation.md 强化指南 - 动态资源分配
- 2 tasks/administer-cluster/hardening-dra.md 在集群中强化动态资源分配（DRA）
- 1 reference/access-authn-authz/rbac.md 使用 RBAC 鉴权

## q131 · troubleshoot · [x] confirmed
给 kubeadm 集群加新节点时，kubeadm join 报令牌无效，原来的加入令牌过期了怎么办？
- 2 tasks/administer-cluster/kubeadm/adding-linux-nodes.md 添加 Linux 工作节点
- 2 tasks/administer-cluster/kubeadm/adding-windows-nodes.md 添加 Windows 工作节点
- 1 reference/setup-tools/kubeadm/kubeadm-token.md kubeadm token

## q132 · paraphrase · [x] confirmed
不装 kubectl，能不能直接用 curl 之类的工具调用集群的 API？
- 2 tasks/administer-cluster/access-cluster-api.md 使用 Kubernetes API 访问集群
- 2 tasks/access-application-cluster/access-cluster.md 访问集群
- 1 reference/using-api/client-libraries.md 客户端库

## q133 · term · [x] confirmed
kubelet 的内存管理器（Memory Manager）是做什么的，它的 Static 策略怎么分配内存？
- 2 tasks/administer-cluster/memory-manager.md 控制节点上的内存管理策略
- 1 concepts/resource-management/resource-managers.md 资源管理器
- 1 concepts/policy/node-resource-managers.md 节点资源管理器
- 1 tasks/administer-cluster/topology-manager.md 控制节点上的拓扑管理策略

## q134 · identifier · [x] confirmed
kubectl get 的 --field-selector 怎么写，能按哪些字段筛选，比如只看 Running 的 Pod？
- 2 concepts/overview/working-with-objects/field-selectors.md 字段选择算符
- 1 concepts/overview/working-with-objects/labels.md 标签和选择算符
- 1 reference/kubectl/quick-reference.md kubectl 快速参考

## q135 · howto · [x] confirmed
用 kubeadm 搭的集群里，Windows 工作节点要怎么升级？
- 2 tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md 升级 Windows 节点
- 1 tasks/administer-cluster/kubeadm/kubeadm-upgrade.md 升级 kubeadm 集群

## q136 · troubleshoot · [x] confirmed
在 Mac 上照着教程开启了 kubectl 的 bash 自动补全，按 Tab 却没有反应，怎么回事？
- 2 tasks/tools/included/optional-kubectl-configs-bash-mac.md macOS 系统上的 bash 自动补全
- 2 tasks/tools/install-kubectl-macos.md 在 macOS 系统上安装和设置 kubectl

## q137 · troubleshoot · [x] confirmed
Pod 调度到节点后一直卡在等待卷挂接，那台节点上已经挂了很多云盘，是不是有数量上限？
- 2 concepts/storage/storage-limits.md 特定于节点的卷数限制

## q138 · troubleshoot · [x] confirmed
集群升级后原来的 PodSecurityPolicy 不起作用了，现在该用什么来替代？
- 2 concepts/security/pod-security-policy.md Pod 安全策略
- 2 tasks/configure-pod-container/migrate-from-psp.md 从 PodSecurityPolicy 迁移到内置的 PodSecurity 准入控制器
- 1 concepts/security/pod-security-admission.md Pod 安全性准入
- 1 reference/using-api/deprecation-guide.md 已弃用 API 的迁移指南

## q139 · term · [x] confirmed
调度策略里的 predicates 和 priorities 现在还能用吗，被什么取代了？
- 2 reference/scheduling/policies.md 调度策略
- 1 reference/scheduling/config.md 调度器配置
- 1 concepts/scheduling-eviction/kube-scheduler.md Kubernetes 调度器

## q140 · paraphrase · [x] confirmed
用 DRA 分配设备时，描述“有哪些设备”“设备分成哪几类”和“Pod 要哪种设备”的分别是哪些 API 对象？
- 2 concepts/resource-management/dynamic-resource-allocation/dra-api.md DRA API 对象
- 1 concepts/resource-management/dynamic-resource-allocation/_index.md 动态资源分配
- 1 tasks/configure-pod-container/assign-resources/allocate-devices-dra.md 使用 DRA 为工作负载分配设备

## q141 · identifier · [x] confirmed
怎么打开 EventedPLEG 特性，让 kubelet 改用 CRI 事件而不是轮询来获取容器状态？
- 2 tasks/administer-cluster/switch-to-evented-pleg.md 从轮询切换为基于 CRI 事件的更新来获取容器状态
- 1 reference/command-line-tools-reference/feature-gates/EventedPLEG.md EventedPLEG

## q142 · paraphrase · [ ] confirmed
Windows 节点上没有 cgroup，Kubernetes 是怎么限制容器能用多少内存和 CPU 的？
- 2 concepts/configuration/windows-resource-management.md Windows 节点的资源管理
- 1 concepts/windows/intro.md Kubernetes 中的 Windows 容器

## q143 · howto · [x] confirmed
一个环境变量的值想用另外几个环境变量拼出来，在 Pod 的配置里怎么写？
- 2 tasks/inject-data-application/define-interdependent-environment-variables.md 定义相互依赖的环境变量
- 1 tasks/inject-data-application/define-environment-variable-container.md 为容器设置环境变量

## q144 · term · [ ] confirmed
扩缩 Deployment 是怎么回事，扩出来的新 Pod 怎么分担 Service 的流量？
- 2 tutorials/kubernetes-basics/scale/scale-intro.md 运行多实例的应用
- 1 concepts/workloads/controllers/deployment.md Deployments
- 1 concepts/services-networking/service.md 服务（Service）

## q145 · troubleshoot · [x] confirmed
删掉一个 Deployment 以后，它创建的 ReplicaSet 和 Pod 却还留着，这是怎么回事？
- 2 tasks/administer-cluster/use-cascading-deletion.md 在集群中使用级联删除
- 2 concepts/architecture/garbage-collection.md 垃圾收集
- 1 concepts/overview/working-with-objects/owners-dependents.md 属主与附属

## q146 · term · [x] confirmed
kubelet 的拓扑管理器、CPU 管理器、内存管理器和设备管理器各自负责什么？
- 2 concepts/resource-management/resource-managers.md 资源管理器
- 1 concepts/policy/node-resource-managers.md 节点资源管理器
- 1 tasks/administer-cluster/topology-manager.md 控制节点上的拓扑管理策略
- 1 tasks/administer-cluster/cpu-management-policies.md 控制节点上的 CPU 管理策略
- 1 tasks/administer-cluster/memory-manager.md 控制节点上的内存管理策略

## q147 · howto · [x] confirmed
怎么在应用容器启动之前，先用一个 Init 容器把网页文件下载到共享卷里？
- 2 tasks/configure-pod-container/configure-pod-initialization.md 配置 Pod 初始化
- 1 concepts/workloads/pods/init-containers.md Init 容器
- 1 tasks/access-application-cluster/communicate-containers-same-pod-shared-volume.md 同 Pod 内的容器使用共享卷通信

## q148 · paraphrase · [x] confirmed
有个缓存服务只该跑在装了固态硬盘的机器上，而且每台这样的机器都要跑一份，怎么部署？
- 2 tasks/manage-daemon/pods-some-nodes.md 仅在某些节点上运行 Pod
- 2 concepts/workloads/controllers/daemonset.md DaemonSet
- 1 concepts/scheduling-eviction/assign-pod-node.md 将 Pod 指派给节点

## q149 · identifier · [x] confirmed
安装 DRA 驱动之后，怎么用 kubectl get resourceslices 确认驱动已经把设备发布出来了？
- 2 tutorials/cluster-management/install-use-dra.md 安装驱动并使用 DRA 来分配设备
- 1 tasks/configure-pod-container/assign-resources/set-up-dra-cluster.md 在集群中安装 DRA
- 1 tasks/configure-pod-container/assign-resources/allocate-devices-dra.md 使用 DRA 为工作负载分配设备
- 1 concepts/resource-management/dynamic-resource-allocation/dra-api.md DRA API 对象

## q150 · paraphrase · [x] confirmed
集群准备上线了，安全方面有哪些事项需要逐项核对？
- 2 concepts/security/security-checklist.md 安全检查清单
- 1 tasks/administer-cluster/securing-a-cluster.md 保护集群
- 1 concepts/security/application-security-checklist.md 应用安全检查清单

## q151 · troubleshoot · [x] confirmed
Pod 被驱逐了，事件里说是临时存储（ephemeral-storage）用量超过了限制，这是怎么回事？
- 2 concepts/storage/ephemeral-storage.md 本地临时存储
- 1 concepts/configuration/manage-resources-containers.md 为 Pod 和容器管理资源
- 1 concepts/scheduling-eviction/node-pressure-eviction.md 节点压力驱逐

## q152 · term · [x] confirmed
EndpointSlice 是什么，它和 Service 是什么关系？
- 2 concepts/services-networking/endpoint-slices.md EndpointSlice
- 1 reference/glossary/endpoint-slice.md EndpointSlice
- 1 concepts/services-networking/service.md 服务（Service）

## q153 · identifier · [x] confirmed
怎么用 DRA 的设备污点（DeviceTaintRule）把一块出故障的设备隔离出去？
- 2 concepts/resource-management/dynamic-resource-allocation/device-taints.md 设备污点与容忍度
- 1 concepts/scheduling-eviction/taint-and-toleration.md 污点和容忍度

## q154 · howto · [x] confirmed
怎么让 API 服务器连接 kubelet 时校验 kubelet 的服务证书？
- 2 concepts/architecture/control-plane-node-communication.md 节点与控制面之间的通信
- 1 reference/access-authn-authz/kubelet-authn-authz.md kubelet 认证/鉴权

## q155 · troubleshoot · [x] confirmed
节点上的系统进程和 kubelet 被 Pod 挤得没有资源，节点变得很不稳定，怎么给它们预留资源？
- 2 tasks/administer-cluster/reserve-compute-resources.md 为系统守护进程预留计算资源
- 1 concepts/scheduling-eviction/node-pressure-eviction.md 节点压力驱逐

## q156 · identifier · [x] confirmed
怎么用 kubectl rollout history 和 kubectl rollout undo 把 DaemonSet 回滚到某个历史版本？
- 2 tasks/manage-daemon/rollback-daemon-set.md 对 DaemonSet 执行回滚
- 1 tasks/manage-daemon/update-daemon-set.md 对 DaemonSet 执行滚动更新

## q157 · term · [x] confirmed
什么是节点自注册，kubelet 是怎么把所在的机器注册成集群节点的？
- 2 concepts/architecture/nodes.md 节点

## q158 · paraphrase · [x] confirmed
给 Pod 的安全要求分成宽松、基本、严格三档，每一档具体禁止了哪些设置？
- 2 concepts/security/pod-security-standards.md Pod 安全性标准
- 1 concepts/security/pod-security-admission.md Pod 安全性准入

## q159 · troubleshoot · [x] confirmed
节点失联后，上面 StatefulSet 的 Pod 一直卡在 Terminating 或 Unknown 状态，怎么处理？
- 2 tasks/run-application/force-delete-stateful-set-pod.md 强制删除 StatefulSet 中的 Pod
- 1 tasks/run-application/delete-stateful-set.md 删除 StatefulSet
- 1 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期

## q160 · howto · [x] confirmed
怎么给 Pod 开启用户命名空间，让容器里的 root 用户在宿主机上没有特权？
- 2 tasks/configure-pod-container/user-namespaces.md 为 Pod 配置 user 名字空间
- 1 concepts/workloads/pods/user-namespaces.md 用户命名空间
