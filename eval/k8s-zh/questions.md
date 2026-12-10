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
the same way (see the note at the start of batch 3). q161–q260 are batch 4, a test set of
100 questions sized to test one comparison; its topics were drawn the same way (see the note
at the start of batch 4). q261–q410 are batch 5, a test set of 150 questions sized to
test two candidates batch 4 pointed to; its topics were drawn the same way (see the note at
the start of batch 5).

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

# Batch 4: q161–q260

**Why.** Batch 3 replicated the large findings and left one gap close to settled: the vector
path added to the hand-set weights was ahead on both sets no choice was made on, each time
as a description. Batch 4 is a test set of 100 questions sized to test that one comparison
(README, "Batch 4"). Every confirmed batch-4 question goes into the held-out half and is
evaluated on its own.

**How the topics were chosen.** As for batch 3, by `scripts/draw_targets.py`, here with seed
20261210, run once on this file as it stood with 160 questions; 306 pages could be drawn.
Quotas, fixed before the draw: 20 of each type. Pages were taken in drawn order; each got
one question that it answers, of a type that suits it, preferring types with more quota
left. A page was skipped only when it repeated a need already asked. `draw-batch4.md` lists
the outcome for each page looked at.

**How the labels were made.** As for batches 2 and 3: drafted by the model from the drawn
page, page titles, the folder structure and the pages the drawn page links to, without
running bodycraft. The drawn page is graded 2 in its question, and pages that include it
are graded as a reader sees them. Review follows the rules above, and a question dropped in
review is not replaced, so the review cannot steer which pages the batch covers.

**Review record.** Reviewed by the repository owner on 2026-12-10; the ticks were committed
together with the drafts (`106bdb8`). All 100 questions were confirmed, with every drafted
judgement accepted unchanged, including the seven questions with a second page graded 2
(q170, q181, q185, q205, q222, q239, q246), the troubleshoot questions whose symptom was
taken from what the page describes (q249, q252, q253, q256, q259), and q225, which the draw
log flagged as possibly the same need as q48; it was kept. As for the earlier batches, the
labels are the drafting model's reading of the pages as checked by one person. The confirmed
labels were then frozen and every batch-4 question was put in the held-out half with
`bodycraft split --extend split-3.json --into heldout` (`split-4.json`), which kept every
earlier question in the half it was in.

## q161 · term · [x] confirmed
kube-scheduler 是怎么给一个新 Pod 挑选节点的，过滤和打分两步分别做什么？
- 2 concepts/scheduling-eviction/kube-scheduler.md Kubernetes 调度器
- 1 concepts/scheduling-eviction/scheduling-framework.md 调度框架
- 1 reference/scheduling/policies.md 调度策略
- 1 reference/scheduling/config.md 调度器配置
- 1 reference/glossary/kube-scheduler.md kube-scheduler

## q162 · paraphrase · [x] confirmed
写一个和集群打交道的程序，怎么在运行时知道这个集群支持哪些资源类型和 API 版本？
- 2 concepts/overview/kubernetes-api.md Kubernetes API
- 1 reference/using-api/api-concepts.md Kubernetes API 概念
- 1 reference/using-api/_index.md API 概述
- 1 reference/using-api/client-libraries.md 客户端库

## q163 · troubleshoot · [x] confirmed
更新了 DaemonSet 的 Pod 模板，滚动更新却卡住了，有些节点上一直还是旧版本的 Pod，怎么排查？
- 2 tasks/manage-daemon/update-daemon-set.md 对 DaemonSet 执行滚动更新
- 1 concepts/workloads/controllers/daemonset.md DaemonSet

## q164 · howto · [x] confirmed
不给 Service 开 NodePort 或 LoadBalancer，怎么借助 API 服务器的代理从集群外访问它？
- 2 tasks/access-application-cluster/access-cluster-services.md 访问集群上运行的服务
- 1 tasks/access-application-cluster/access-cluster.md 访问集群
- 1 concepts/cluster-administration/proxies.md Kubernetes 中的代理
- 1 tasks/access-application-cluster/port-forward-access-application-cluster.md 使用端口转发来访问集群中的应用

## q165 · identifier · [x] confirmed
kubeadm 集群建好以后想改 ClusterConfiguration 里的设置，kube-system 下的 kubeadm-config 这个 ConfigMap 怎么改，改完怎么让控制面组件生效？
- 2 tasks/administer-cluster/kubeadm/kubeadm-reconfigure.md 重新配置 kubeadm 集群
- 1 setup/production-environment/tools/kubeadm/control-plane-flags.md 使用 kubeadm API 定制组件
- 1 reference/setup-tools/kubeadm/kubeadm-init-phase.md kubeadm init phase
- 1 reference/config-api/kubeadm-config.v1beta4.md kubeadm 配置 (v1beta4)

## q166 · term · [x] confirmed
PodGroup 的干扰模式是什么，Pod 模式和 PodGroup 模式在抢占时有什么不同？
- 2 concepts/workloads/workload-api/disruption-and-priority.md Pod 组干扰和优先级
- 1 concepts/scheduling-eviction/workload-aware-preemption.md 工作负载感知的抢占
- 1 concepts/scheduling-eviction/pod-priority-preemption.md Pod 优先级和抢占
- 1 concepts/workloads/workload-api/_index.md Workload API

## q167 · howto · [x] confirmed
怎么在一台节点上创建静态 Pod，让 kubelet 不经过 API 服务器直接管理它？
- 2 tasks/configure-pod-container/static-pod.md 创建静态 Pod
- 1 concepts/workloads/pods/static-pods.md 静态 Pod
- 1 tasks/administer-cluster/kubelet-config-file.md 通过配置文件设置 kubelet 参数
- 1 reference/glossary/static-pod.md 静态 Pod（Static Pod）

## q168 · paraphrase · [x] confirmed
手上只有一台 Linux 机器，没有控制面，能不能只装 kubelet 和容器运行时就把容器跑起来？
- 2 tutorials/cluster-management/kubelet-standalone.md 以独立模式运行 kubelet
- 1 tasks/configure-pod-container/static-pod.md 创建静态 Pod
- 1 concepts/workloads/pods/static-pods.md 静态 Pod
- 1 setup/production-environment/container-runtimes.md 容器运行时

## q169 · identifier · [x] confirmed
怎么用 minikube start 在自己电脑上启动一个学习用的 Kubernetes 集群，再用 kubectl 确认它已经起来了？
- 2 tutorials/kubernetes-basics/create-cluster/cluster-intro.md 使用 Minikube 创建集群
- 1 tutorials/hello-minikube.md 你好，Minikube
- 1 reference/glossary/minikube.md Minikube

## q170 · troubleshoot · [x] confirmed
节点一直用 Docker Engine 做容器运行时，集群升级到 1.24 以后 kubelet 不能再直接用 Docker 了，这是怎么回事，该怎么迁移？
- 2 reference/node/topics-on-dockershim-and-cri-compatible-runtimes.md 关于 dockershim 移除和使用兼容 CRI 运行时的文章
- 2 tasks/administer-cluster/migrating-from-dockershim/_index.md 从 Dockershim 迁移
- 1 tasks/administer-cluster/migrating-from-dockershim/change-runtime-containerd.md 将节点上的容器运行时从 Docker Engine 改为 containerd
- 1 tasks/administer-cluster/migrating-from-dockershim/check-if-dockershim-removal-affects-you.md 检查移除 Dockershim 是否对你有影响
- 1 reference/glossary/dockershim.md Dockershim

## q171 · troubleshoot · [x] confirmed
提交的 PodGroup 一个 Pod 都没有被绑定，状态里的 PodGroupScheduled 状况是 False，这代表什么，为什么整组都不调度？
- 2 concepts/scheduling-eviction/podgroup-scheduling.md PodGroup 调度
- 1 concepts/scheduling-eviction/gang-scheduling.md 编组调度（Gang Scheduling）
- 1 concepts/workloads/workload-api/_index.md Workload API

## q172 · identifier · [x] confirmed
metrics.k8s.io/v1beta1 里的 PodMetrics 和 NodeMetrics 对象有哪些字段，usage 和 window 分别表示什么？
- 2 reference/external-api/metrics.v1beta1.md Kubernetes 指标 (v1beta1)
- 1 tasks/debug/debug-cluster/resource-metrics-pipeline.md 资源指标管道
- 1 reference/instrumentation/node-metrics.md 节点指标数据

## q173 · howto · [x] confirmed
用 kubeadm 把节点加入集群时，怎么只执行加入流程里的某几个步骤（比如只跑预检），其余的自己来做？
- 2 reference/setup-tools/kubeadm/kubeadm-join-phase.md kubeadm join phase
- 1 reference/setup-tools/kubeadm/kubeadm-join.md kubeadm join

## q174 · paraphrase · [x] confirmed
节点要按计划关机维护，怎么让 kubelet 先给上面的 Pod 留出时间正常退出？
- 2 concepts/cluster-administration/node-shutdown.md 节点关闭
- 1 tasks/administer-cluster/safely-drain-node.md 安全地清空一个节点
- 1 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期

## q175 · howto · [x] confirmed
想用 Calico 来实现 NetworkPolicy，怎么在用 kubeadm 搭的本地集群上部署它？
- 2 tasks/administer-cluster/network-policy-provider/calico-network-policy.md 使用 Calico 提供 NetworkPolicy
- 1 tasks/administer-cluster/declare-network-policy.md 声明网络策略
- 1 concepts/services-networking/network-policies.md 网络策略

## q176 · term · [x] confirmed
节点一致性测试是什么，它检查节点的哪些方面？
- 2 setup/best-practices/node-conformance.md 校验节点设置

## q177 · identifier · [x] confirmed
kubeadm alpha 下面现在还有哪些试验性的命令？
- 2 reference/setup-tools/kubeadm/kubeadm-alpha.md kubeadm alpha

## q178 · paraphrase · [x] confirmed
新版本想先只放一小部分真实流量试试，没问题再全面切过去，在 Kubernetes 里怎么做？
- 2 tutorials/stateless-application/canary-deployment.md 使用金丝雀部署发布版本
- 1 concepts/workloads/management.md 管理工作负载
- 1 concepts/services-networking/gateway.md Gateway API

## q179 · term · [x] confirmed
RuntimeClass 是什么，怎么让不同的 Pod 使用不同的容器运行时配置？
- 2 concepts/containers/runtime-class.md 容器运行时类（Runtime Class）
- 1 concepts/scheduling-eviction/pod-overhead.md Pod 开销
- 1 setup/production-environment/container-runtimes.md 容器运行时

## q180 · troubleshoot · [x] confirmed
想不重建 Pod 直接调大容器的 CPU，调整请求却一直显示不可行（Infeasible），这是怎么回事？
- 2 tasks/configure-pod-container/resize-container-resources.md 调整分配给容器的 CPU 和内存资源
- 1 tasks/configure-pod-container/resize-pod-resources.md 调整分配给 Pod 的 CPU 和内存资源

## q181 · howto · [x] confirmed
怎么创建一个 DaemonSet，让集群里每个节点上都运行一个 Pod？
- 2 tasks/manage-daemon/create-daemon-set.md 构建一个基本的 DaemonSet
- 2 concepts/workloads/controllers/daemonset.md DaemonSet

## q182 · identifier · [x] confirmed
怎么用 kubectl 查看节点的 podCIDRs 和 Pod 的 status.podIPs，确认双协议栈已经生效？
- 2 tasks/network/validate-dual-stack.md 验证 IPv4/IPv6 双协议栈
- 1 concepts/services-networking/dual-stack.md IPv4/IPv6 双协议栈
- 1 setup/production-environment/tools/kubeadm/dual-stack-support.md 使用 kubeadm 支持双协议栈

## q183 · troubleshoot · [x] confirmed
Pod 一直处于 ImagePullBackOff 状态，这是什么意思，Kubernetes 会怎么重试拉取？
- 2 concepts/containers/images.md 镜像
- 1 tasks/configure-pod-container/pull-image-private-registry.md 从私有仓库拉取镜像
- 1 tasks/debug/debug-application/debug-pods.md 调试 Pod

## q184 · term · [x] confirmed
调度框架是什么，调度器插件可以挂在哪些扩展点上？
- 2 concepts/scheduling-eviction/scheduling-framework.md 调度框架
- 1 reference/scheduling/config.md 调度器配置
- 1 concepts/scheduling-eviction/kube-scheduler.md Kubernetes 调度器

## q185 · paraphrase · [x] confirmed
不想自己写准入 Webhook 服务，能不能用几行表达式就拦下不合规的资源，或者自动给对象加上默认标签？
- 2 reference/access-authn-authz/admission-policy-tutorial.md 验证和变更准入策略（Validating and Mutating Admission Policies）
- 2 reference/access-authn-authz/validating-admission-policy.md 验证准入策略（ValidatingAdmissionPolicy）
- 2 reference/access-authn-authz/mutating-admission-policy.md 变更性准入策略
- 1 tutorials/cluster-management/admission-policies.md 探索验证与变更准入策略
- 1 reference/access-authn-authz/admission-controllers.md Kubernetes 中的准入控制

## q186 · troubleshoot · [x] confirmed
准备把集群升级到下一个次要版本，apt 却找不到新版本的 kubeadm 和 kubelet，这是怎么回事？
- 2 tasks/administer-cluster/kubeadm/change-package-repository.md 更改 Kubernetes 软件包仓库
- 1 tasks/administer-cluster/kubeadm/kubeadm-upgrade.md 升级 kubeadm 集群
- 1 tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md 升级 Linux 节点
- 1 setup/production-environment/tools/kubeadm/install-kubeadm.md 安装 kubeadm

## q187 · paraphrase · [x] confirmed
写自动化脚本调用 kubectl，怎么避免 kubectl 或集群升级以后脚本的输出变了、脚本就坏掉？
- 2 reference/kubectl/conventions.md kubectl 的用法约定
- 1 reference/kubectl/jsonpath.md JSONPath 支持

## q188 · howto · [x] confirmed
Pod 里的程序要调用 Kubernetes API，怎么找到 API 服务器的地址，又用什么凭据认证？
- 2 tasks/run-application/access-api-from-pod.md 从 Pod 中访问 Kubernetes API
- 1 tasks/configure-pod-container/configure-service-account.md 为 Pod 配置服务账号
- 1 reference/using-api/client-libraries.md 客户端库
- 1 tasks/administer-cluster/access-cluster-api.md 使用 Kubernetes API 访问集群
- 1 concepts/security/service-accounts.md 服务账号

## q189 · term · [x] confirmed
Kubernetes 的网络模型要求 Pod 之间怎么通信，集群里有哪几类 IP 地址范围？
- 2 concepts/cluster-administration/networking.md 集群网络系统
- 1 concepts/services-networking/_index.md 服务、负载均衡和联网
- 1 concepts/extend-kubernetes/compute-storage-net/network-plugins.md 网络插件
- 1 concepts/services-networking/dual-stack.md IPv4/IPv6 双协议栈

## q190 · identifier · [x] confirmed
容器退出时，怎么用 terminationMessagePath 和 terminationMessagePolicy 把失败原因写出来，让 kubectl describe 看得到？
- 2 tasks/debug/debug-application/determine-reason-pod-failure.md 确定 Pod 失败的原因
- 1 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期
- 1 tasks/debug/debug-application/debug-pods.md 调试 Pod

## q191 · term · [x] confirmed
高可用集群的堆叠 etcd 拓扑和外部 etcd 拓扑有什么区别，各有什么优缺点？
- 2 setup/production-environment/tools/kubeadm/ha-topology.md 高可用拓扑选项
- 1 setup/production-environment/tools/kubeadm/high-availability.md 利用 kubeadm 创建高可用集群
- 1 setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md 使用 kubeadm 创建一个高可用 etcd 集群

## q192 · troubleshoot · [x] confirmed
把边车改成内置边车容器（放进 initContainers 并设 restartPolicy: Always）以后没有生效，可能是什么原因？
- 2 tutorials/configuration/pod-sidecar-containers.md 使用边车（Sidecar）容器
- 1 concepts/workloads/pods/sidecar-containers.md 边车容器

## q193 · identifier · [x] confirmed
API 服务器的 /livez 和 /readyz 端点怎么用，怎么只看其中某一项检查（比如 etcd）的结果？
- 2 reference/using-api/health-checks.md Kubernetes API 健康端点

## q194 · howto · [x] confirmed
怎么用 Antrea 作为 CNI 插件，给 kubeadm 搭的集群提供 NetworkPolicy？
- 2 tasks/administer-cluster/network-policy-provider/antrea-network-policy.md 使用 Antrea 提供 NetworkPolicy
- 1 tasks/administer-cluster/declare-network-policy.md 声明网络策略
- 1 concepts/services-networking/network-policies.md 网络策略

## q195 · troubleshoot · [x] confirmed
建好了 Service，可是通过它访问后端 Pod 一直没有响应，该从哪些方面一步步排查？
- 2 tasks/debug/debug-application/debug-service.md 调试 Service
- 1 tasks/debug/debug-application/debug-pods.md 调试 Pod
- 1 concepts/services-networking/service.md 服务（Service）
- 1 tasks/administer-cluster/dns-debugging-resolution.md 调试 DNS 问题

## q196 · paraphrase · [x] confirmed
要列出集群里成千上万个对象，一次全拿回来太大了，能不能分批一页一页地取？
- 2 reference/using-api/api-concepts.md Kubernetes API 概念

## q197 · identifier · [x] confirmed
怎么查看当前装的 kubeadm 是哪个版本？
- 2 reference/setup-tools/kubeadm/kubeadm-version.md kubeadm version

## q198 · term · [x] confirmed
Kubernetes 推荐使用的通用标签有哪些，app.kubernetes.io/name 和 app.kubernetes.io/instance 有什么区别？
- 2 concepts/overview/working-with-objects/common-labels.md 推荐使用的标签
- 1 concepts/overview/working-with-objects/labels.md 标签和选择算符
- 1 reference/labels-annotations-taints/_index.md 常用的标签、注解和污点

## q199 · paraphrase · [x] confirmed
Pod 里的程序要把某个域名解析到指定的 IP，又不想去改 DNS，怎么办？
- 2 tasks/network/customize-hosts-file-for-pods.md 使用 HostAliases 向 Pod /etc/hosts 文件添加条目
- 1 concepts/services-networking/dns-pod-service.md Service 与 Pod 的 DNS

## q200 · howto · [x] confirmed
怎么查看某个节点上 kubelet 收集的节点、Pod 和容器的资源统计数据？
- 2 reference/instrumentation/node-metrics.md 节点指标数据
- 1 tasks/debug/debug-cluster/resource-metrics-pipeline.md 资源指标管道
- 1 reference/instrumentation/understand-psi-metrics.md 了解压力阻塞信息（PSI）指标
- 1 reference/instrumentation/cri-pod-container-metrics.md CRI Pod 和容器指标

## q201 · identifier · [x] confirmed
怎么用 kubectl 的 --as 和 --as-group 伪装成另一个用户，检查他能不能执行某个操作？
- 2 reference/access-authn-authz/user-impersonation.md 用户伪装
- 1 reference/access-authn-authz/authentication.md 用户认证
- 1 reference/access-authn-authz/rbac.md 使用 RBAC 鉴权

## q202 · term · [x] confirmed
Kubernetes 的 IPv4/IPv6 双协议栈能提供哪些功能，启用它需要满足什么条件？
- 2 concepts/services-networking/dual-stack.md IPv4/IPv6 双协议栈
- 1 tasks/network/validate-dual-stack.md 验证 IPv4/IPv6 双协议栈
- 1 setup/production-environment/tools/kubeadm/dual-stack-support.md 使用 kubeadm 支持双协议栈
- 1 concepts/cluster-administration/networking.md 集群网络系统

## q203 · howto · [x] confirmed
怎么用 openssl 之类的工具，手动给集群生成 CA 和 API 服务器证书？
- 2 tasks/administer-cluster/certificates.md 手动生成证书
- 1 setup/best-practices/certificates.md PKI 证书和要求
- 1 tasks/tls/managing-tls-in-a-cluster.md 管理集群中的 TLS 认证

## q204 · troubleshoot · [x] confirmed
kubeadm init 一直卡在拉取控制面组件的镜像，能不能先查出需要哪些镜像，提前拉好？
- 2 reference/setup-tools/kubeadm/kubeadm-config.md kubeadm config
- 1 reference/setup-tools/kubeadm/kubeadm-init.md kubeadm init
- 1 setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md 对 kubeadm 进行故障排查

## q205 · paraphrase · [x] confirmed
在 Windows 上用 PowerShell 敲 kubectl 命令，能不能按 Tab 键自动带出后面的子命令和参数？
- 2 tasks/tools/included/optional-kubectl-configs-pwsh.md PowerShell 自动补全
- 2 tasks/tools/install-kubectl-windows.md 在 Windows 上安装 kubectl

## q206 · paraphrase · [x] confirmed
我是写应用的开发者，不管集群，部署之前自己这边在安全上该检查哪些设置？
- 2 concepts/security/application-security-checklist.md 应用安全检查清单
- 1 concepts/security/security-checklist.md 安全检查清单
- 1 tasks/configure-pod-container/security-context.md 为 Pod 或容器配置安全上下文
- 1 concepts/security/pod-security-standards.md Pod 安全性标准

## q207 · howto · [x] confirmed
怎么创建和删除名字空间，用它把一个集群分成开发和生产两套环境？
- 2 tasks/administer-cluster/namespaces.md 通过名字空间共享集群
- 1 concepts/overview/working-with-objects/namespaces.md 名字空间

## q208 · troubleshoot · [x] confirmed
想删掉一个 PodGroup，它却一直删不掉，停在删除中，这是为什么？
- 2 concepts/workloads/podgroup-api/lifecycle.md PodGroup 生命周期
- 1 concepts/workloads/podgroup-api/_index.md PodGroup API

## q209 · paraphrase · [x] confirmed
想练手部署一个有网页前端、后面接主从数据库的多层网站，文档里有没有一步步带着做的例子？
- 2 tutorials/stateless-application/guestbook.md 示例：使用 Redis 部署 PHP 留言板应用
- 1 tutorials/stateful-application/mysql-wordpress-persistent-volume.md 示例：使用持久卷部署 WordPress 和 MySQL

## q210 · term · [x] confirmed
卷快照类（VolumeSnapshotClass）是什么，它的删除策略 deletionPolicy 起什么作用？
- 2 concepts/storage/volume-snapshot-classes.md 卷快照类
- 1 concepts/storage/volume-snapshots.md 卷快照

## q211 · identifier · [x] confirmed
Kubernetes 官方公布的 CVE 列表能不能用 RSS 或 JSON Feed 订阅？
- 2 reference/issues-security/official-cve-feed.md 官方 CVE 订阅源
- 1 reference/issues-security/security.md Kubernetes 安全和信息披露

## q212 · howto · [x] confirmed
怎么不用 root 权限运行 kubelet、容器运行时这些节点组件（也就是 Rootless 模式）？
- 2 tasks/administer-cluster/kubelet-in-userns.md 以非 root 用户身份运行 Kubernetes 节点组件
- 1 concepts/workloads/pods/user-namespaces.md 用户命名空间

## q213 · identifier · [x] confirmed
怎么用 kompose convert 把 docker-compose.yaml 转成 Kubernetes 的 Deployment 和 Service 清单？
- 2 tasks/configure-pod-container/translate-compose-kubernetes.md 将 Docker Compose 文件转换为 Kubernetes 资源

## q214 · troubleshoot · [x] confirmed
给 CRD 写了结构化模式以后，创建定制对象时在 spec 里多写的字段保存后就不见了，为什么？
- 2 tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md 使用 CustomResourceDefinition 扩展 Kubernetes API
- 1 concepts/extend-kubernetes/api-extension/custom-resources.md 定制资源

## q215 · troubleshoot · [x] confirmed
API 服务器忙的时候，有些请求一直排队或被拒绝，怎么查它们被分到了哪个 FlowSchema 和优先级？
- 2 reference/debug-cluster/flow-control.md 流控
- 1 concepts/cluster-administration/flow-control.md API 优先级和公平性

## q216 · term · [x] confirmed
存储容量跟踪是什么，调度器怎么借助 CSIStorageCapacity 避免把 Pod 放到存储不够的节点上？
- 2 concepts/storage/storage-capacity.md 存储容量
- 1 reference/kubernetes-api/config-and-storage-resources/csi-storage-capacity-v1.md CSIStorageCapacity

## q217 · howto · [x] confirmed
集群的 CA 证书要换新的，怎么手动轮换 CA 证书而不让集群中断？
- 2 tasks/tls/manual-rotation-of-ca-certificates.md 手动轮换 CA 证书
- 1 setup/best-practices/certificates.md PKI 证书和要求
- 1 tasks/administer-cluster/kubeadm/kubeadm-certs.md 使用 kubeadm 进行证书管理

## q218 · paraphrase · [x] confirmed
kubelet 进程卡死不响应了，能不能让操作系统自己发现并把它重启？
- 2 reference/node/systemd-watchdog.md kubelet systemd 看门狗

## q219 · identifier · [x] confirmed
怎么用 kubectl create deployment 部署第一个应用，再用 kubectl get deployments 查看它？
- 2 tutorials/kubernetes-basics/deploy-app/deploy-intro.md 使用 kubectl 创建 Deployment
- 1 concepts/workloads/controllers/deployment.md Deployments
- 1 tutorials/hello-minikube.md 你好，Minikube

## q220 · term · [x] confirmed
seccomp 是什么，Kubernetes 里有哪几种方式给 Pod 或容器指定 seccomp 配置文件？
- 2 reference/node/seccomp.md Seccomp 和 Kubernetes
- 1 tutorials/security/seccomp.md 使用 seccomp 限制容器的系统调用
- 1 tasks/configure-pod-container/security-context.md 为 Pod 或容器配置安全上下文

## q221 · howto · [x] confirmed
怎么让 Pod 用 PersistentVolume 做存储，从创建 PV、PVC 到挂进 Pod 要做哪几步？
- 2 tasks/configure-pod-container/configure-persistent-volume-storage.md 配置 Pod 以使用 PersistentVolume 作为存储
- 1 concepts/storage/persistent-volumes.md 持久卷

## q222 · paraphrase · [x] confirmed
容器里的程序想知道自己所在 Pod 的名字、标签和资源限制，又不想去调 API，有什么办法？
- 2 tasks/inject-data-application/downward-api-volume-expose-pod-information.md 通过文件将 Pod 信息呈现给容器
- 2 concepts/workloads/pods/downward-api.md Downward API
- 1 tasks/inject-data-application/environment-variable-expose-pod-information.md 通过环境变量将 Pod 信息呈现给容器

## q223 · troubleshoot · [x] confirmed
节点从 Docker Engine 换成别的容器运行时以后，有的监控或安全代理拿不到容器的数据了，怎么查哪些代理还依赖 Docker？
- 2 tasks/administer-cluster/migrating-from-dockershim/migrating-telemetry-and-security-agents.md 从 dockershim 迁移遥测和安全代理
- 1 tasks/administer-cluster/migrating-from-dockershim/check-if-dockershim-removal-affects-you.md 检查移除 Dockershim 是否对你有影响
- 1 tasks/administer-cluster/migrating-from-dockershim/_index.md 从 Dockershim 迁移

## q224 · identifier · [x] confirmed
用 --authorization-webhook-config-file 开启 Webhook 鉴权模式时，配置文件怎么写，API 服务器发给外部服务的 SubjectAccessReview 长什么样？
- 2 reference/access-authn-authz/webhook.md Webhook 模式
- 1 reference/access-authn-authz/authorization.md 鉴权
- 1 reference/kubernetes-api/authorization-resources/subject-access-review-v1.md SubjectAccessReview

## q225 · troubleshoot · [x] confirmed
在一个命名空间里创建 Pod 被拒绝，提示容器的内存请求低于允许的最小值，这是怎么回事？
- 2 tasks/administer-cluster/manage-resources/memory-constraint-namespace.md 配置命名空间的最小和最大内存约束
- 1 tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md 为命名空间配置 CPU 最小和最大约束
- 1 concepts/policy/limit-range.md 限制范围（LimitRange）

## q226 · identifier · [x] confirmed
怎么用 kube-apiserver 的 --runtime-config 参数开启或关闭某个 API 版本？
- 2 tasks/administer-cluster/enable-disable-api.md 启用/禁用 Kubernetes API
- 1 reference/command-line-tools-reference/kube-apiserver.md kube-apiserver

## q227 · howto · [x] confirmed
下载的 Kubernetes 二进制文件和容器镜像，怎么验证它们确实带着官方的签名？
- 2 tasks/administer-cluster/verify-signed-artifacts.md 验证已签名容器镜像

## q228 · paraphrase · [x] confirmed
有一批差不多的活，每个只差一个参数，想从一份模板批量生成很多个 Job 一起跑，怎么弄？
- 2 tasks/job/parallel-processing-expansion.md 使用展开的方式进行并行处理
- 1 concepts/workloads/controllers/job.md Job

## q229 · howto · [x] confirmed
升级 Kubernetes 集群大致要按什么顺序做，升级完以后还有哪些收尾工作？
- 2 tasks/administer-cluster/cluster-upgrade.md 升级集群
- 1 tasks/administer-cluster/kubeadm/kubeadm-upgrade.md 升级 kubeadm 集群

## q230 · identifier · [x] confirmed
kubeadm upgrade plan、apply、node 这几个子命令分别在什么时候用？
- 2 reference/setup-tools/kubeadm/kubeadm-upgrade.md kubeadm upgrade
- 1 tasks/administer-cluster/kubeadm/kubeadm-upgrade.md 升级 kubeadm 集群

## q231 · term · [x] confirmed
Kubernetes 里的控制器是什么，控制回路是怎么让集群的当前状态向期望状态靠拢的？
- 2 concepts/architecture/controller.md 控制器
- 1 reference/glossary/controller.md 控制器（Controller）

## q232 · paraphrase · [x] confirmed
集群的 API 服务器没有暴露到公网，我只能 SSH 登录一台跳板机，怎么在自己电脑上用 kubectl 访问它？
- 2 tasks/extend-kubernetes/socks5-proxy-access-api.md 使用 SOCKS5 代理访问 Kubernetes API

## q233 · identifier · [x] confirmed
kubelet 在节点的 /var/lib/kubelet 下面都放了什么，它的证书和设备插件的检查点文件分别在哪？
- 2 reference/node/kubelet-files.md kubelet 所使用的本地文件和路径

## q234 · howto · [x] confirmed
怎么查看 kubeadm 集群里现有的引导令牌，并删掉不再需要的？
- 2 reference/setup-tools/kubeadm/kubeadm-token.md kubeadm token
- 1 reference/access-authn-authz/bootstrap-tokens.md 使用启动引导令牌（Bootstrap Tokens）认证

## q235 · term · [x] confirmed
Pod 开销（Pod Overhead）是什么，它对调度和资源配额有什么影响？
- 2 concepts/scheduling-eviction/pod-overhead.md Pod 开销
- 1 concepts/containers/runtime-class.md 容器运行时类（Runtime Class）

## q236 · term · [x] confirmed
CGroup v2 是什么，和 v1 相比有哪些改进，Kubernetes 节点要用它需要满足什么条件？
- 2 concepts/architecture/cgroups.md 关于 CGroup v2
- 1 reference/glossary/cgroup.md 控制组（cgroup；control group）

## q237 · paraphrase · [x] confirmed
Pod 通过动态资源分配拿到了一块设备，容器里的程序怎么知道分到的是哪块设备、它有什么属性？
- 2 tasks/configure-pod-container/assign-resources/access-dra-device-metadata.md 访问 DRA 设备元数据
- 1 concepts/resource-management/dynamic-resource-allocation/dra-observability.md 动态资源的可观测性

## q238 · term · [x] confirmed
准入控制器是什么，它在 API 服务器处理请求的哪个阶段起作用？
- 2 reference/access-authn-authz/admission-controllers.md Kubernetes 中的准入控制
- 1 reference/access-authn-authz/extensible-admission-controllers.md 动态准入控制
- 1 reference/glossary/admission-controller.md 准入控制器（Admission Controller）

## q239 · howto · [x] confirmed
kubeadm 搭的集群里，怎么给另一个用户生成一个能访问集群的 kubeconfig 文件？
- 2 reference/setup-tools/kubeadm/kubeadm-kubeconfig.md kubeadm kubeconfig
- 2 tasks/administer-cluster/kubeadm/kubeadm-certs.md 使用 kubeadm 进行证书管理
- 1 reference/access-authn-authz/certificate-signing-requests.md 证书和证书签名请求

## q240 · paraphrase · [x] confirmed
好几个团队要共用一个集群，怎么让他们彼此隔开，谁也看不到、抢不走别人的资源？
- 2 concepts/security/multi-tenancy.md 多租户
- 1 concepts/overview/working-with-objects/namespaces.md 名字空间
- 1 concepts/policy/resource-quotas.md 资源配额

## q241 · term · [x] confirmed
ReplicationController 是什么，为什么现在推荐用 Deployment 加 ReplicaSet 来代替它？
- 2 concepts/workloads/controllers/replicationcontroller.md ReplicationController
- 1 concepts/workloads/controllers/replicaset.md ReplicaSet
- 1 reference/glossary/replication-controller.md 副本控制器（ReplicationController）

## q242 · troubleshoot · [x] confirmed
创建对象时报错说名称不合法、不是有效的 DNS 子域名，对象的名称到底要满足哪些规则？
- 2 concepts/overview/working-with-objects/names.md 对象名称和 ID

## q243 · term · [x] confirmed
Pod 级资源管理器是什么，它和按容器分别分配 CPU、内存的做法有什么不同？
- 2 concepts/resource-management/pod-level-resource-managers.md Pod 级资源管理器
- 1 reference/node/pod-level-resource-managers.md Pod 级资源管理器参考
- 1 tutorials/cluster-management/use-pod-level-resource-managers.md 使用 Pod 级资源与 kubelet 资源管理器
- 1 tasks/configure-pod-container/assign-pod-level-resources.md 分配 Pod 级别 CPU 和内存资源

## q244 · identifier · [x] confirmed
怎么让 kube-apiserver 和 kubelet 用 OpenTelemetry 导出追踪数据，配置里要写什么？
- 2 concepts/cluster-administration/system-traces.md 追踪 Kubernetes 系统组件
- 1 reference/config-api/apiserver-config.v1.md kube-apiserver 配置 (v1)

## q245 · identifier · [x] confirmed
怎么用 --authorization-mode=ABAC 和 --authorization-policy-file 开启 ABAC 鉴权，策略文件里每一行怎么写？
- 2 reference/access-authn-authz/abac.md 使用 ABAC 鉴权
- 1 reference/access-authn-authz/authorization.md 鉴权

## q246 · howto · [x] confirmed
怎么查看 kubeadm 集群里各个证书还剩多久过期？
- 2 reference/setup-tools/kubeadm/kubeadm-certs.md kubeadm certs
- 2 tasks/administer-cluster/kubeadm/kubeadm-certs.md 使用 kubeadm 进行证书管理

## q247 · paraphrase · [x] confirmed
刚开始用 kubectl，命令那么多，大致能分成哪几类，各自是用来干什么的？
- 2 reference/kubectl/introduction.md kubectl 介绍
- 1 reference/kubectl/_index.md 命令行工具（kubectl）
- 1 reference/kubectl/quick-reference.md kubectl 快速参考

## q248 · howto · [x] confirmed
之前给 Secret 开了静态加密，现在想关掉，怎么把已经加密存储的数据解密回去？
- 2 tasks/administer-cluster/decrypt-data.md 解密已静态加密的机密数据
- 1 tasks/administer-cluster/encrypt-data.md 静态加密机密数据

## q249 · troubleshoot · [x] confirmed
用 kubectl patch 给 Deployment 的 Pod 加一个容器，换成 --type merge 以后原来的容器被整个替换掉了，为什么？
- 2 tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md 使用 kubectl patch 更新 API 对象

## q250 · identifier · [x] confirmed
DRA 的标准设备属性 resource.kubernetes.io/numaNode、pciBusID 表示什么，matchAttribute 约束怎么用它们？
- 2 reference/node/dra-standard-device-attributes.md 动态资源分配的标准设备属性
- 1 concepts/resource-management/dynamic-resource-allocation/_index.md 动态资源分配

## q251 · term · [x] confirmed
服务账号（ServiceAccount）是什么，和给人用的普通用户账号有什么区别？
- 2 concepts/security/service-accounts.md 服务账号
- 1 tasks/configure-pod-container/configure-service-account.md 为 Pod 配置服务账号
- 1 reference/glossary/service-account.md ServiceAccount

## q252 · troubleshoot · [x] confirmed
给一个对象的 ownerReferences 指向了另一个名字空间里的对象，集群里出现了 OwnerRefInvalidNamespace 警告事件，这是为什么？
- 2 concepts/overview/working-with-objects/owners-dependents.md 属主与附属

## q253 · troubleshoot · [x] confirmed
节点上明明装了 4 块 GPU，kubectl describe node 里可分配的却只剩 3 块，这是怎么回事？
- 2 concepts/extend-kubernetes/compute-storage-net/device-plugins.md 设备插件

## q254 · term · [x] confirmed
启动引导令牌（Bootstrap Token）是什么，令牌是什么格式，在集群里以什么形式存放？
- 2 reference/access-authn-authz/bootstrap-tokens.md 使用启动引导令牌（Bootstrap Tokens）认证
- 1 reference/setup-tools/kubeadm/kubeadm-token.md kubeadm token

## q255 · paraphrase · [x] confirmed
常用的一串 kubectl 操作，能不能包装成一个自己的新子命令，像内置命令那样用 kubectl 来调？
- 2 tasks/extend-kubectl/kubectl-plugins.md 用插件扩展 kubectl

## q256 · troubleshoot · [x] confirmed
集群建好以后才发现默认的 Service IP 网段和公司内网冲突，能不能把它换成别的网段？
- 2 tasks/network/reconfigure-default-service-ip-ranges.md 重新配置 Kubernetes 默认的 ServiceCIDR
- 1 tasks/network/extend-service-ip-ranges.md 扩展 Service IP 范围

## q257 · howto · [x] confirmed
怎么给容器设置启动之后马上要做的操作，以及被停止之前要先做的操作？
- 2 tasks/configure-pod-container/attach-handler-lifecycle-event.md 为容器的生命周期事件设置处理函数
- 1 concepts/containers/container-lifecycle-hooks.md 容器生命周期回调

## q258 · paraphrase · [x] confirmed
想限制容器里的进程能用哪些系统调用、能访问哪些文件，Linux 本身提供了哪些手段，Kubernetes 里怎么用？
- 2 concepts/security/linux-kernel-security-constraints.md 针对 Pod 和容器的 Linux 内核安全约束
- 1 tasks/configure-pod-container/security-context.md 为 Pod 或容器配置安全上下文
- 1 reference/node/seccomp.md Seccomp 和 Kubernetes
- 1 tutorials/security/apparmor.md 使用 AppArmor 限制容器对资源的访问

## q259 · troubleshoot · [x] confirmed
新节点的 kubelet 启动引导时提交的证书签名请求一直没人批复，节点拿不到客户端证书，要怎么配置自动批复？
- 2 reference/access-authn-authz/kubelet-tls-bootstrapping.md TLS 启动引导
- 1 reference/access-authn-authz/certificate-signing-requests.md 证书和证书签名请求

## q260 · identifier · [x] confirmed
KYAML 格式里对象用 {}、数组用 []、字符串必须加双引号，这和普通的 YAML 写法有什么不同？
- 2 reference/encodings/kyaml.md KYAML 参考

# Batch 5: q261–q410

**Why.** Batch 4 settled its one comparison and pointed to two candidates: dropping the
`semantic` profile with the vector path on, and `unit_share` 0.75 for the hand-set weights.
Batch 5 is a test set of 150 questions sized to test both (README, "Batch 5"). Every
confirmed batch-5 question goes into the held-out half and is evaluated on its own.

**How the topics were chosen.** As for batches 3 and 4, by `scripts/draw_targets.py`, here
with seed 202612105, run once on this file as it stood with 260 questions; 203 pages could
be drawn. Quotas, fixed before the draw: 30 of each type. Pages were taken in drawn order;
each got one question that it answers, of a type that suits it, preferring types with more
quota left. A page was skipped when it repeated a need already asked, and got no question
when it suited only types whose quota was full. `draw-batch5.md` lists the outcome for each
page looked at.

**How the labels were made.** As for batches 2 to 4: drafted by the model from the drawn
page, page titles, the folder structure and the pages the drawn page links to, without
running bodycraft. The drawn page is graded 2 in its question, and pages that include it
are graded as a reader sees them. Review follows the rules above, and a question dropped in
review is not replaced, so the review cannot steer which pages the batch covers.

**Review record.** Reviewed by the repository owner on 2026-12-10; the ticks were committed
together with the drafts (`19aaed1`), all but one. All 150 questions were confirmed, with
every drafted judgement accepted unchanged, including the six questions the draw log flagged
as possibly a need already asked (q309, q339, q362, q372, q408, and q405 on the page whose
provider list is a generated table); all were kept. q395 was left unticked in that commit by
oversight and was ticked afterwards, before anything ran on batch 5. As for the earlier
batches, the labels are the drafting model's reading of the pages as checked by one person.
The confirmed labels were then frozen and every batch-5 question was put in the held-out half
with `bodycraft split --extend split-4.json --into heldout` (`split-5.json`), which kept every
earlier question in the half it was in.

## q261 · howto · [x] confirmed
怎么在集群里启用动态资源分配（DRA），装好设备驱动并创建 DeviceClass？
- 2 tasks/configure-pod-container/assign-resources/set-up-dra-cluster.md 在集群中安装 DRA
- 1 tasks/configure-pod-container/assign-resources/allocate-devices-dra.md 使用 DRA 为工作负载分配设备
- 1 concepts/resource-management/dynamic-resource-allocation/_index.md 动态资源分配

## q262 · paraphrase · [x] confirmed
想让几条准入规则在 API 服务器一启动就生效，而且谁都没法通过 API 把它们删掉或改掉，能做到吗？
- 2 reference/access-authn-authz/manifest-admission-control.md 基于清单的准入控制
- 1 reference/access-authn-authz/extensible-admission-controllers.md 动态准入控制
- 1 reference/access-authn-authz/validating-admission-policy.md 验证准入策略（ValidatingAdmissionPolicy）

## q263 · identifier · [x] confirmed
PodGroup 的 spec.schedulingPolicy 里 basic 和 gang 两种策略怎么写，有什么区别？
- 2 concepts/workloads/workload-api/policies.md PodGroup 调度策略
- 1 concepts/scheduling-eviction/gang-scheduling.md 编组调度（Gang Scheduling）
- 1 concepts/scheduling-eviction/podgroup-scheduling.md PodGroup 调度
- 1 concepts/workloads/podgroup-api/_index.md PodGroup API

## q264 · term · [x] confirmed
巨页（HugePage）是什么，Pod 怎么申请使用巨页，有哪些限制？
- 2 tasks/manage-hugepages/scheduling-hugepages.md 管理巨页（HugePage）
- 1 concepts/configuration/manage-resources-containers.md 为 Pod 和容器管理资源

## q265 · paraphrase · [x] confirmed
公司有不少 Windows 程序，能不能和 Linux 程序放在同一个 Kubernetes 集群里管，有哪些做不到的？
- 2 concepts/windows/intro.md Kubernetes 中的 Windows 容器
- 1 concepts/windows/user-guide.md 在 Kubernetes 中运行 Windows 容器的指南

## q266 · term · [x] confirmed
Kubernetes 的弃用策略是什么，一个 API 版本被标为弃用以后还会保留多久？
- 2 reference/deprecation-policy.md Kubernetes 弃用策略
- 1 reference/using-api/deprecation-guide.md 已弃用 API 的迁移指南
- 1 reference/using-api/_index.md API 概述

## q267 · identifier · [x] confirmed
怎么用 KubeSchedulerConfiguration 文件给 kube-scheduler 配置多个调度模板（profiles），再让 Pod 用 schedulerName 选择？
- 2 reference/scheduling/config.md 调度器配置
- 1 tasks/extend-kubernetes/configure-multiple-schedulers.md 配置多个调度器
- 1 concepts/scheduling-eviction/scheduling-framework.md 调度框架

## q268 · troubleshoot · [x] confirmed
流量高峰时新扩出来的 Pod 总要 Pending 好一阵，等集群加完节点才跑起来，能不能提前留出空位？
- 2 tasks/administer-cluster/node-overprovisioning.md 为集群超配节点容量
- 1 concepts/scheduling-eviction/pod-priority-preemption.md Pod 优先级和抢占

## q269 · howto · [x] confirmed
怎么用 StatefulSet 和无头 Service 在 Kubernetes 上部署一个 Cassandra 数据库集群？
- 2 tutorials/stateful-application/cassandra.md 示例：使用 StatefulSet 部署 Cassandra
- 1 concepts/workloads/controllers/statefulset.md StatefulSet

## q270 · term · [x] confirmed
DRA 里的可分区设备和可消耗容量是什么，分别解决什么问题？
- 2 concepts/resource-management/dynamic-resource-allocation/dra-features.md DRA 特性
- 1 concepts/resource-management/dynamic-resource-allocation/_index.md 动态资源分配

## q271 · troubleshoot · [x] confirmed
用 kubectl scale 手动改了 Deployment 的副本数，过一会儿又被改回去了，这是为什么？
- 2 tasks/run-application/scale-deployment.md 手动水平扩缩 Deployment
- 1 concepts/workloads/autoscaling/horizontal-pod-autoscale.md Pod 水平自动扩缩

## q272 · paraphrase · [x] confirmed
电脑上装的 kubectl 比集群新了好几个版本，还能放心用吗？
- 2 concepts/overview/kubectl.md kubectl 命令行工具
- 1 tasks/tools/install-kubectl-linux.md 在 Linux 系统中安装并设置 kubectl
- 1 tasks/tools/install-kubectl-macos.md 在 macOS 系统上安装和设置 kubectl

## q273 · howto · [x] confirmed
怎么用 kubeadm 搭一个允许节点使用交换内存的集群，节点上的 swap 和 kubelet 要怎么配置？
- 2 tutorials/cluster-management/provision-swap-memory.md 在 Kubernetes 节点上配置交换内存
- 1 reference/node/swap-behavior.md Linux 节点的交换（Swap）行为

## q274 · troubleshoot · [x] confirmed
滚动更新时旧 Pod 一进入终止状态，正在处理的连接就断了，怎么让它先把已有连接处理完？
- 2 tutorials/services/pods-and-endpoint-termination-flow.md 探索 Pod 及其端点的终止行为
- 1 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期
- 1 concepts/services-networking/endpoint-slices.md EndpointSlice

## q275 · identifier · [x] confirmed
Kubernetes 集群的 DNS 插件现在推荐用 CoreDNS 吗，kubeadm 会默认把它装上吗？
- 2 tasks/access-application-cluster/configure-dns-cluster.md 为集群配置 DNS
- 1 tasks/administer-cluster/dns-custom-nameservers.md 自定义 DNS 服务
- 1 concepts/services-networking/dns-pod-service.md Service 与 Pod 的 DNS

## q276 · troubleshoot · [x] confirmed
Windows 节点上的 Pod 里 ping 不通集群外的地址，是网络坏了吗？
- 2 tasks/debug/debug-cluster/windows.md Windows 调试技巧
- 1 concepts/services-networking/windows-networking.md Windows 网络

## q277 · identifier · [x] confirmed
NodePort 和 LoadBalancer 类型的 Service 怎么用 externalTrafficPolicy: Local 保留客户端的源 IP？
- 2 tutorials/services/source-ip.md 使用源 IP
- 1 tasks/access-application-cluster/create-external-load-balancer.md 创建外部负载均衡器
- 1 reference/networking/virtual-ips.md 虚拟 IP 和服务代理

## q278 · howto · [x] confirmed
怎么暂停一个 Deployment 的上线，趁暂停攒几处改动，再一次性恢复上线？
- 2 tasks/run-application/update-deployment-rolling.md 更新 Deployment 而不中断服务
- 1 concepts/workloads/controllers/deployment.md Deployments

## q279 · term · [x] confirmed
cgroup 驱动是什么，cgroupfs 和 systemd 两种驱动有什么区别，为什么 kubelet 和容器运行时要用同一种？
- 2 setup/production-environment/container-runtimes.md 容器运行时
- 1 concepts/architecture/cgroups.md 关于 CGroup v2

## q280 · paraphrase · [x] confirmed
管理集群里的对象，是直接敲命令、拿 YAML 文件去 create，还是用 apply 让系统自己对比改动，各有什么讲究？
- 2 concepts/overview/working-with-objects/object-management.md Kubernetes 对象管理
- 1 tasks/manage-kubernetes-objects/declarative-config.md 使用配置文件对 Kubernetes 对象进行声明式管理
- 1 tasks/manage-kubernetes-objects/imperative-config.md 使用配置文件对 Kubernetes 对象进行命令式管理
- 1 tasks/manage-kubernetes-objects/imperative-command.md 使用指令式命令管理 Kubernetes 对象

## q281 · howto · [x] confirmed
怎么防止容器里的程序让节点自动加载一些不需要的内核模块？
- 2 tasks/administer-cluster/securing-a-cluster.md 保护集群

## q282 · identifier · [x] confirmed
怎么在节点上用 crictl pods、crictl ps 和 crictl logs 直接查看 Pod、容器和容器日志？
- 2 tasks/debug/debug-cluster/crictl.md 使用 crictl 对 Kubernetes 节点进行调试

## q283 · paraphrase · [x] confirmed
容器里的程序怎么知道自己的主机名、跑在哪个 Pod 里，以及集群里有哪些 Service？
- 2 concepts/containers/container-environment.md 容器环境
- 1 concepts/workloads/pods/downward-api.md Downward API
- 1 tasks/inject-data-application/downward-api-volume-expose-pod-information.md 通过文件将 Pod 信息呈现给容器

## q284 · identifier · [x] confirmed
启用 API 聚合层时，kube-apiserver 要配哪些参数，比如 --requestheader-client-ca-file 和 --proxy-client-cert-file？
- 2 tasks/extend-kubernetes/configure-aggregation-layer.md 配置聚合层
- 1 concepts/extend-kubernetes/api-extension/apiserver-aggregation.md Kubernetes API 聚合层
- 1 tasks/extend-kubernetes/setup-extension-api-server.md 安装一个扩展的 API server

## q285 · troubleshoot · [x] confirmed
装了一个准入 Webhook 以后，Webhook 服务一挂，集群里连 Pod 都创建不了，怎么避免？
- 2 reference/access-authn-authz/extensible-admission-controllers.md 动态准入控制
- 1 reference/access-authn-authz/admission-controllers.md Kubernetes 中的准入控制
- 1 concepts/cluster-administration/admission-webhooks-good-practices.md Admission Webhook 良好实践

## q286 · howto · [x] confirmed
怎么让 Init 容器生成一个文件，再把文件里的值设成主容器的环境变量？
- 2 tasks/inject-data-application/define-environment-variable-via-file.md 使用 Init 容器定义环境变量值
- 1 tasks/inject-data-application/define-environment-variable-container.md 为容器设置环境变量

## q287 · term · [x] confirmed
Kubernetes 支持的几种身份认证机制各有什么风险，生产集群推荐用哪种？
- 2 concepts/security/hardening-guide/authentication-mechanisms.md 加固指南 - 身份认证机制
- 1 reference/access-authn-authz/authentication.md 用户认证

## q288 · troubleshoot · [x] confirmed
在 kubelet 的配置目录里放了几个配置片段，结果有的设置没生效，多份配置是按什么顺序合并的？
- 2 tasks/administer-cluster/kubelet-config-file.md 通过配置文件设置 kubelet 参数
- 1 reference/node/kubelet-config-directory-merging.md kubelet 配置目录合并

## q289 · paraphrase · [x] confirmed
清单文件按目录分了好几层，能不能一条 kubectl 命令就把整个目录树里的资源都创建出来？
- 2 concepts/workloads/management.md 管理工作负载

## q290 · troubleshoot · [x] confirmed
用同一个虚拟机模板克隆出几台机器装 kubeadm，结果安装失败，可能是什么原因？
- 2 setup/production-environment/tools/kubeadm/install-kubeadm.md 安装 kubeadm
- 1 setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md 对 kubeadm 进行故障排查

## q291 · howto · [x] confirmed
怎么把一个已经在用的 PersistentVolume 的访问模式从 ReadWriteOnce 改成 ReadWriteOncePod？
- 2 tasks/administer-cluster/change-pv-access-mode-readwriteoncepod.md 将 PersistentVolume 的访问模式更改为 ReadWriteOncePod
- 1 concepts/storage/persistent-volumes.md 持久卷

## q292 · identifier · [x] confirmed
用 kubeadm init 建集群时，怎么在 ClusterConfiguration 里用 extraArgs 给 kube-apiserver 加启动参数？
- 2 setup/production-environment/tools/kubeadm/control-plane-flags.md 使用 kubeadm API 定制组件
- 1 reference/config-api/kubeadm-config.v1beta4.md kubeadm 配置 (v1beta4)
- 1 tasks/administer-cluster/kubeadm/kubeadm-reconfigure.md 重新配置 kubeadm 集群

## q293 · paraphrase · [x] confirmed
以前用 PodSecurityPolicy 写的那些限制，换成现在的 Pod 安全标准，各自落在哪一档？
- 2 reference/access-authn-authz/psp-to-pod-security-standards.md 从 PodSecurityPolicy 映射到 Pod 安全性标准
- 1 tasks/configure-pod-container/migrate-from-psp.md 从 PodSecurityPolicy 迁移到内置的 PodSecurity 准入控制器
- 1 concepts/security/pod-security-standards.md Pod 安全性标准

## q294 · howto · [x] confirmed
怎么部署 Kubernetes Dashboard，再通过 kubectl proxy 在浏览器里打开它？
- 2 tasks/access-application-cluster/web-ui-dashboard.md 部署和访问 Kubernetes 仪表板（Dashboard）

## q295 · term · [x] confirmed
节点声明式特性是什么，节点上报的特性信息怎么帮控制面在混合版本的集群里做调度和校验？
- 2 concepts/scheduling-eviction/node-declared-features.md 节点声明式特性

## q296 · term · [x] confirmed
Kubernetes 里没有表示普通用户的对象，那普通用户和服务账号分别是怎么通过认证的？
- 2 reference/access-authn-authz/authentication.md 用户认证
- 1 concepts/security/hardening-guide/authentication-mechanisms.md 加固指南 - 身份认证机制

## q297 · identifier · [x] confirmed
怎么用 kubectl get nodes -o wide 查看每个节点用的是哪种容器运行时？
- 2 tasks/administer-cluster/migrating-from-dockershim/find-out-runtime-you-use.md 查明节点上所使用的容器运行时

## q298 · term · [x] confirmed
Kubernetes 由哪些组件组成，控制平面和每个节点上分别运行着什么？
- 2 concepts/overview/components.md Kubernetes 组件
- 1 concepts/architecture/_index.md Kubernetes 架构

## q299 · paraphrase · [x] confirmed
某个程序疯狂地请求 API 服务器，会不会把别人的请求都挤掉，Kubernetes 有什么保护？
- 2 concepts/cluster-administration/flow-control.md API 优先级和公平性
- 1 reference/debug-cluster/flow-control.md 流控

## q300 · identifier · [x] confirmed
Service 的 protocol 字段能填哪些协议，SCTP 和 UDP 都支持吗？
- 2 reference/networking/service-protocols.md Service 所用的协议
- 1 concepts/services-networking/service.md 服务（Service）

## q301 · term · [x] confirmed
存储版本是什么，它和 API 版本有什么关系，为什么会影响静态加密？
- 2 concepts/overview/working-with-objects/storage-version.md 存储版本
- 1 tasks/manage-kubernetes-objects/storage-version-migration.md 使用存储版本迁移功能来迁移 Kubernetes 对象

## q302 · paraphrase · [x] confirmed
同一个 Pod 里的边车容器想看到主容器的进程，还要给它发信号，能做到吗？
- 2 tasks/configure-pod-container/share-process-namespace.md 在 Pod 中的容器之间共享进程命名空间

## q303 · howto · [x] confirmed
怎么用 kubeadm 创建一个 IPv4/IPv6 双协议栈的集群？
- 2 setup/production-environment/tools/kubeadm/dual-stack-support.md 使用 kubeadm 支持双协议栈
- 1 concepts/services-networking/dual-stack.md IPv4/IPv6 双协议栈
- 1 tasks/network/validate-dual-stack.md 验证 IPv4/IPv6 双协议栈

## q304 · troubleshoot · [x] confirmed
Job 里的程序遇到重试也没用的错误，以特定退出码退出，却还是一遍遍重试到 backoffLimit 用完，怎么让它立刻失败？
- 2 tasks/job/pod-failure-policy.md 使用 Pod 失效策略处理可重试和不可重试的 Pod 失效
- 1 concepts/workloads/controllers/job.md Job

## q305 · term · [x] confirmed
Kubernetes 里有哪几种自动扩缩工作负载的方式，水平扩缩和垂直扩缩有什么区别？
- 2 concepts/workloads/autoscaling.md 自动扩缩工作负载
- 1 concepts/workloads/autoscaling/horizontal-pod-autoscale.md Pod 水平自动扩缩

## q306 · howto · [x] confirmed
怎么向 Kubernetes 项目报告一个安全漏洞？
- 2 reference/issues-security/security.md Kubernetes 安全和信息披露
- 1 reference/issues-security/official-cve-feed.md 官方 CVE 订阅源

## q307 · identifier · [x] confirmed
在 Pod 的 spec.resources 里怎么写 Pod 级别的 CPU 和内存请求与限制，和容器级别的设置同时存在时怎么算？
- 2 tasks/configure-pod-container/assign-pod-level-resources.md 分配 Pod 级别 CPU 和内存资源
- 1 concepts/configuration/manage-resources-containers.md 为 Pod 和容器管理资源

## q308 · paraphrase · [x] confirmed
想限制某个 Pod 进出的网络带宽，Kubernetes 自己能做到吗？
- 2 concepts/extend-kubernetes/compute-storage-net/network-plugins.md 网络插件

## q309 · troubleshoot · [x] confirmed
只给容器设了 CPU 限制、没设 CPU 请求，结果 Pod 占的请求量比预想的大，调度不上去，这是为什么？
- 2 tasks/configure-pod-container/assign-cpu-resource.md 为容器和 Pods 分配 CPU 资源
- 1 concepts/configuration/manage-resources-containers.md 为 Pod 和容器管理资源

## q310 · howto · [x] confirmed
怎么用 Kustomize 的基准（base）和覆盖（overlay），让开发和生产环境共用一套清单、只改不同的部分？
- 2 tasks/manage-kubernetes-objects/kustomization.md 使用 Kustomize 对 Kubernetes 对象进行声明式管理

## q311 · identifier · [x] confirmed
kustomization.yaml 里的 secretGenerator 怎么写，才能从文件或字面值生成 Secret？
- 2 tasks/configmap-secret/managing-secret-using-kustomize.md 使用 Kustomize 管理 Secret
- 1 tasks/manage-kubernetes-objects/kustomization.md 使用 Kustomize 对 Kubernetes 对象进行声明式管理

## q312 · term · [x] confirmed
Pod 安全性准入的 enforce、audit、warn 三种模式有什么区别，违反了策略分别会怎样？
- 2 concepts/security/pod-security-admission.md Pod 安全性准入
- 1 tasks/configure-pod-container/enforce-standards-namespace-labels.md 使用名字空间标签来实施 Pod 安全性标准
- 1 concepts/security/pod-security-standards.md Pod 安全性标准

## q313 · identifier · [x] confirmed
怎么在 securityContext 里用 appArmorProfile 字段给容器指定 AppArmor 配置文件？
- 2 tutorials/security/apparmor.md 使用 AppArmor 限制容器对资源的访问
- 1 concepts/security/linux-kernel-security-constraints.md 针对 Pod 和容器的 Linux 内核安全约束
- 1 tasks/configure-pod-container/security-context.md 为 Pod 或容器配置安全上下文

## q314 · troubleshoot · [x] confirmed
用 kubectl apply --server-side 更新对象时报冲突，说有些字段归别的管理器所有，该怎么处理？
- 2 reference/using-api/server-side-apply.md 服务器端应用（Server-Side Apply）

## q315 · troubleshoot · [x] confirmed
一个修改型准入 Webhook 和集群里的某个控制器反复改同一个对象，对象被没完没了地更新，怎么查出并避免这种循环？
- 2 concepts/cluster-administration/admission-webhooks-good-practices.md Admission Webhook 良好实践
- 1 reference/access-authn-authz/extensible-admission-controllers.md 动态准入控制

## q316 · term · [x] confirmed
CompositePodGroup 和它下面的子组之间是什么属主关系，创建时要按什么顺序？
- 2 concepts/workloads/compositepodgroup-api/lifecycle.md CompositePodGroup 生命周期
- 1 concepts/workloads/compositepodgroup-api/_index.md CompositePodGroup API

## q317 · paraphrase · [x] confirmed
一整组 Pod 要一起调度，节点上又没地方了，调度器会怎么挑别的 Pod 赶走，能不能尽量少赶几个？
- 2 concepts/scheduling-eviction/workload-aware-preemption.md 工作负载感知的抢占
- 1 concepts/workloads/workload-api/disruption-and-priority.md Pod 组干扰和优先级
- 1 concepts/scheduling-eviction/pod-priority-preemption.md Pod 优先级和抢占

## q318 · troubleshoot · [x] confirmed
在 kubectl 的 -o jsonpath 里写正则表达式去匹配 Pod 名字，结果不行，是写法不对吗？
- 2 reference/kubectl/jsonpath.md JSONPath 支持

## q319 · paraphrase · [x] confirmed
想把一个 Secret、一个 ConfigMap 和 Pod 自己的标签信息放进容器里的同一个目录，能做到吗？
- 2 tasks/configure-pod-container/configure-projected-volume-storage.md 配置 Pod 使用投射卷作存储
- 1 concepts/storage/projected-volumes.md 投射卷

## q320 · identifier · [x] confirmed
custom.metrics.k8s.io/v1beta2 API 返回的 MetricValue 里有哪些字段？
- 2 reference/external-api/custom-metrics.v1beta2.md Kubernetes 自定义指标 (v1beta2)

## q321 · howto · [x] confirmed
怎么把自己写的调度器打包成 Deployment 跑在集群里，和默认调度器同时工作？
- 2 tasks/extend-kubernetes/configure-multiple-schedulers.md 配置多个调度器

## q322 · howto · [x] confirmed
节点上已经发布了 example.com/dongle 这样的扩展资源，Pod 里的容器要怎么申请使用它？
- 2 tasks/configure-pod-container/extended-resource.md 为容器分派扩展资源
- 1 tasks/administer-cluster/extended-resource-node.md 为节点发布扩展资源
- 1 concepts/configuration/manage-resources-containers.md 为 Pod 和容器管理资源

## q323 · troubleshoot · [x] confirmed
kubeadm upgrade apply 中途失败了，集群停在升级到一半的状态，怎么恢复？
- 2 tasks/administer-cluster/kubeadm/kubeadm-upgrade.md 升级 kubeadm 集群
- 1 reference/setup-tools/kubeadm/kubeadm-upgrade.md kubeadm upgrade

## q324 · paraphrase · [x] confirmed
Service 的流量能不能尽量留在客户端所在的可用区里，少走跨区网络？
- 2 concepts/services-networking/topology-aware-routing.md 拓扑感知路由
- 1 concepts/services-networking/service.md 服务（Service）

## q325 · term · [x] confirmed
节点状态里的地址、状况、容量与可分配、信息这几部分各记录什么，kubelet 又是怎么用心跳上报节点状态的？
- 2 reference/node/node-status.md 节点状态
- 1 concepts/architecture/nodes.md 节点

## q326 · identifier · [x] confirmed
kubeadm reset 分成哪几个阶段，能不能只单独运行其中的 cleanup-node 阶段？
- 2 reference/setup-tools/kubeadm/kubeadm-reset-phase.md kubeadm reset phase
- 1 reference/setup-tools/kubeadm/kubeadm-reset.md kubeadm reset

## q327 · paraphrase · [x] confirmed
kubelet 提供的 Pod 和容器资源用量指标，能不能不靠 cAdvisor，直接从容器运行时那里拿？
- 2 reference/instrumentation/cri-pod-container-metrics.md CRI Pod 和容器指标

## q328 · term · [x] confirmed
卷属性类（VolumeAttributesClass）是什么，它和存储类有什么不同，能用来改已有卷的哪些属性？
- 2 concepts/storage/volume-attributes-classes.md 卷属性类
- 1 concepts/storage/storage-classes.md 存储类（StorageClass）
- 1 concepts/storage/persistent-volumes.md 持久卷

## q329 · howto · [x] confirmed
怎么用节点级日志代理或者边车容器，把集群里所有容器的日志集中收集起来？
- 2 concepts/cluster-administration/logging.md 日志架构

## q330 · term · [x] confirmed
PSI 压力阻塞信息指标是什么，里面的 some 和 full 有什么区别？
- 2 reference/instrumentation/understand-psi-metrics.md 了解压力阻塞信息（PSI）指标

## q331 · troubleshoot · [x] confirmed
Pod 里写了调度组，可它引用的 PodGroup 还没创建，这个 Pod 会一直 Pending 吗？
- 2 concepts/workloads/pods/scheduling-group.md 调度组
- 1 concepts/workloads/podgroup-api/_index.md PodGroup API

## q332 · paraphrase · [x] confirmed
想在对象上记一些构建版本号、负责人联系方式之类的信息，又不打算拿来筛选对象，该写在哪里？
- 2 concepts/overview/working-with-objects/annotations.md 注解
- 1 concepts/overview/working-with-objects/labels.md 标签和选择算符

## q333 · term · [x] confirmed
云控制器管理器是什么，它里面的节点控制器、路由控制器和服务控制器分别做什么？
- 2 concepts/architecture/cloud-controller.md 云控制器管理器
- 1 tasks/administer-cluster/running-cloud-controller.md Kubernetes 云管理控制器

## q334 · troubleshoot · [x] confirmed
调用 Eviction API 驱逐 Pod 一直返回 429 Too Many Requests，驱逐卡住了，是什么原因？
- 2 concepts/scheduling-eviction/api-eviction.md API 发起的驱逐
- 1 tasks/run-application/configure-pdb.md 为应用程序设置干扰预算（Disruption Budget）

## q335 · howto · [x] confirmed
怎么用 kubectl set image 把 Deployment 里的应用更新到新镜像，再确认滚动更新已经完成？
- 2 tutorials/kubernetes-basics/update/update-intro.md 执行滚动更新
- 1 tasks/run-application/update-deployment-rolling.md 更新 Deployment 而不中断服务
- 1 concepts/workloads/controllers/deployment.md Deployments

## q336 · troubleshoot · [x] confirmed
把 StatefulSet 的副本数改小了，Pod 却一个都没少，缩容为什么不生效？
- 2 tasks/run-application/scale-stateful-set.md 扩缩 StatefulSet
- 1 concepts/workloads/controllers/statefulset.md StatefulSet

## q337 · paraphrase · [x] confirmed
同一个 Pod 里一个容器生成文件，另一个容器要读出来用，两个容器之间怎么传文件？
- 2 tasks/access-application-cluster/communicate-containers-same-pod-shared-volume.md 同 Pod 内的容器使用共享卷通信
- 1 concepts/storage/volumes.md 卷

## q338 · identifier · [x] confirmed
容器 lifecycle 里的 postStart 和 preStop 回调怎么写，处理程序可以用 exec、httpGet 还是 sleep？
- 2 concepts/containers/container-lifecycle-hooks.md 容器生命周期回调
- 1 tasks/configure-pod-container/attach-handler-lifecycle-event.md 为容器的生命周期事件设置处理函数

## q339 · term · [x] confirmed
用户命名空间是什么，Pod 里的 UID 和 GID 是怎么映射到宿主机上的，对节点的文件系统有什么要求？
- 2 concepts/workloads/pods/user-namespaces.md 用户命名空间
- 1 tasks/configure-pod-container/user-namespaces.md 为 Pod 配置 user 名字空间

## q340 · term · [x] confirmed
容器运行时接口（CRI）是什么，kubelet 和容器运行时之间是怎么通信的？
- 2 concepts/containers/cri.md 容器运行时接口（CRI）
- 1 setup/production-environment/container-runtimes.md 容器运行时

## q341 · howto · [x] confirmed
怎么给 kube-apiserver 开启审计日志，并用审计策略决定记录哪些请求？
- 2 tasks/debug/debug-cluster/audit.md 审计
- 1 reference/config-api/apiserver-audit.v1.md kube-apiserver Audit 配置（v1）

## q342 · identifier · [x] confirmed
kubelet 设备插件 API 的 v1beta1 版本和哪些 Kubernetes 版本兼容？
- 2 reference/node/device-plugin-api-versions.md Kubelet 设备管理器 API 版本
- 1 concepts/extend-kubernetes/compute-storage-net/device-plugins.md 设备插件

## q343 · paraphrase · [x] confirmed
集群要扩到几千个节点，控制面、etcd 和各种插件分别要提前做哪些准备？
- 2 setup/best-practices/cluster-large.md 大规模集群的注意事项

## q344 · identifier · [x] confirmed
怎么用 kubectl get 的 --sort-by 把 Pod 按重启次数排序，或者把事件按创建时间排序？
- 2 reference/kubectl/quick-reference.md kubectl 快速参考
- 1 reference/kubectl/jsonpath.md JSONPath 支持

## q345 · paraphrase · [x] confirmed
觉得 Ingress 不够用，想按请求头分流、让不同团队各管各的路由规则，有更新的 API 可以用吗？
- 2 concepts/services-networking/gateway.md Gateway API
- 1 concepts/services-networking/ingress.md Ingress

## q346 · howto · [x] confirmed
怎么在集群里部署节点问题检测器，把节点上的内核问题报告成节点状况和事件？
- 2 tasks/debug/debug-cluster/monitor-node-health.md 节点健康监测
- 1 concepts/architecture/nodes.md 节点

## q347 · troubleshoot · [x] confirmed
kube-system 里有个名字带着节点名后缀的 Pod，用 kubectl delete 删掉以后马上又出现了，为什么删不掉？
- 2 concepts/workloads/pods/static-pods.md 静态 Pod
- 1 tasks/configure-pod-container/static-pod.md 创建静态 Pod

## q348 · identifier · [x] confirmed
Kubernetes 各个组件的日志怎么用 -v 参数调详细级别，又怎么改成 JSON 格式输出？
- 2 concepts/cluster-administration/system-logs.md 系统日志

## q349 · troubleshoot · [x] confirmed
Pod 的 PodReadyToStartContainers 状况一直是 False，说明它卡在哪一步了？
- 2 concepts/workloads/pods/pod-condition.md Pod 状况
- 1 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期

## q350 · paraphrase · [x] confirmed
Windows 容器想用只读的根文件系统、给卷设访问权限，这些在 Windows 节点上都支持吗？
- 2 concepts/storage/windows-storage.md Windows 存储
- 1 concepts/windows/intro.md Kubernetes 中的 Windows 容器

## q351 · term · [x] confirmed
集群跨多个可用区运行时，控制面、节点和持久卷分别是怎么按区处理的？
- 2 setup/best-practices/multiple-zones.md 运行于多可用区环境
- 1 concepts/scheduling-eviction/topology-spread-constraints.md Pod 拓扑分布约束

## q352 · howto · [x] confirmed
怎么写一个变更准入策略（MutatingAdmissionPolicy），在资源创建时自动给它加上标签？
- 2 tutorials/cluster-management/admission-policies.md 探索验证与变更准入策略
- 1 reference/access-authn-authz/mutating-admission-policy.md 变更性准入策略

## q353 · term · [x] confirmed
资源度量管道和完整度量管道有什么区别，什么情况下需要完整度量管道？
- 2 tasks/debug/debug-cluster/resource-usage-monitoring.md 资源监控工具
- 1 tasks/debug/debug-cluster/resource-metrics-pipeline.md 资源指标管道

## q354 · identifier · [x] confirmed
kubeadm upgrade apply 和 kubeadm upgrade node 各自分成哪些阶段？
- 2 reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md kubeadm upgrade phases
- 1 reference/setup-tools/kubeadm/kubeadm-upgrade.md kubeadm upgrade

## q355 · paraphrase · [x] confirmed
Pod 因为节点不够一直 Pending 时，能不能让集群自动加机器，闲下来再把多余的节点收掉？
- 2 concepts/cluster-administration/node-autoscaling.md Node 自动扩缩容
- 1 tasks/administer-cluster/node-overprovisioning.md 为集群超配节点容量

## q356 · identifier · [x] confirmed
kube-state-metrics 的指标怎么用，比如用 kube_pod_status_ready 查出所有没就绪的 Pod？
- 2 concepts/cluster-administration/kube-state-metrics.md Kubernetes 对象状态的指标
- 1 concepts/cluster-administration/observability.md 可观测性

## q357 · term · [x] confirmed
Kubernetes 的可观测性分哪几块，指标、日志和链路追踪分别有哪些常用工具？
- 2 concepts/cluster-administration/observability.md 可观测性

## q358 · howto · [x] confirmed
发现了 Kubernetes 本身的 bug（不是安全漏洞），该去哪里提交问题？
- 2 reference/issues-security/issues.md Kubernetes 问题追踪

## q359 · paraphrase · [x] confirmed
节点上的 Pod 访问某个 Service 时，能不能只连本节点上的后端 Pod，不跨节点转发？
- 2 concepts/services-networking/service-traffic-policy.md 服务内部流量策略
- 1 concepts/services-networking/service.md 服务（Service）

## q360 · troubleshoot · [x] confirmed
在容器的 args 里想引用环境变量，或者想用管道、重定向，结果命令没按预期执行，该怎么写？
- 2 tasks/inject-data-application/define-command-argument-container.md 为容器设置启动时要执行的命令和参数
- 1 tasks/inject-data-application/define-environment-variable-container.md 为容器设置环境变量

## q361 · identifier · [x] confirmed
加固 kube-scheduler 时，profiling 和 bind-address 这些设置应该怎么改，为什么？
- 2 concepts/security/hardening-guide/scheduler.md 加固指南 - 调度器配置
- 1 reference/config-api/kube-scheduler-config.v1.md kube-scheduler 配置 (v1)

## q362 · howto · [x] confirmed
怎么只给某一个命名空间打上标签，让它强制执行 baseline 标准，同时对不符合 restricted 的 Pod 发出警告？
- 2 tutorials/security/ns-level-pss.md 在名字空间级别应用 Pod 安全标准
- 1 tasks/configure-pod-container/enforce-standards-namespace-labels.md 使用名字空间标签来实施 Pod 安全性标准
- 1 concepts/security/pod-security-admission.md Pod 安全性准入

## q363 · troubleshoot · [x] confirmed
Pod 一直不调度，kubectl get 显示它的状态是 SchedulingGated，这是怎么回事，怎么让它开始调度？
- 2 concepts/scheduling-eviction/pod-scheduling-readiness.md Pod 调度就绪态

## q364 · term · [x] confirmed
Node 鉴权模式是什么，它怎么限制 kubelet 只能读写和自己节点相关的对象？
- 2 reference/access-authn-authz/node.md 使用 Node 鉴权
- 1 reference/access-authn-authz/authorization.md 鉴权

## q365 · howto · [x] confirmed
怎么用 kuberc 文件给 kubectl 定义命令别名，并让某些命令默认带上指定参数？
- 2 reference/kubectl/kuberc.md kubectl 用户偏好设置（kuberc）
- 1 reference/config-api/kuberc.v1beta1.md kuberc (v1beta1)

## q366 · paraphrase · [x] confirmed
平时用惯了 docker run、docker ps、docker exec，换到 Kubernetes 以后对应的 kubectl 命令是什么？
- 2 reference/kubectl/docker-cli-to-kubectl.md 适用于 Docker 用户的 kubectl

## q367 · troubleshoot · [x] confirmed
Windows 上的 HostProcess 容器启动失败，报 failed to logon user: Access is denied，是什么原因？
- 2 tasks/configure-pod-container/create-hostprocess-pod.md 创建 Windows HostProcess Pod

## q368 · identifier · [x] confirmed
Kubernetes 的声明式 API 验证里，+k8s:required、+k8s:maxLength 这类标签分别表示什么校验规则？
- 2 reference/using-api/declarative-validation.md 声明式 API 验证

## q369 · paraphrase · [x] confirmed
通过 DRA 分配给 Pod 的设备坏了或者状态不健康，能从哪里看出来？
- 2 concepts/resource-management/dynamic-resource-allocation/dra-observability.md 动态资源的可观测性

## q370 · term · [x] confirmed
什么是 API 服务器旁路风险，静态 Pod、kubelet API、etcd 和容器运行时套接字为什么能绕开 API 服务器的管控？
- 2 concepts/security/api-server-bypass-risks.md Kubernetes API 服务器旁路风险

## q371 · howto · [x] confirmed
怎么用 Deployment 加 PersistentVolume 运行一个单实例的 MySQL 数据库？
- 2 tasks/run-application/run-single-instance-stateful-application.md 运行一个单实例有状态应用
- 1 concepts/storage/persistent-volumes.md 持久卷

## q372 · howto · [x] confirmed
怎么用 kustomization 把 WordPress 和 MySQL 连同它们的持久卷一起部署到集群里？
- 2 tutorials/stateful-application/mysql-wordpress-persistent-volume.md 示例：使用持久卷部署 WordPress 和 MySQL
- 1 tasks/manage-kubernetes-objects/kustomization.md 使用 Kustomize 对 Kubernetes 对象进行声明式管理

## q373 · troubleshoot · [x] confirmed
节点换成 containerd 以后，Pod 报 Incompatible CNI versions 或者 Failed to destroy network for sandbox，怎么解决？
- 2 tasks/administer-cluster/migrating-from-dockershim/troubleshooting-cni-plugin-related-errors.md 排查 CNI 插件相关的错误
- 1 concepts/extend-kubernetes/compute-storage-net/network-plugins.md 网络插件

## q374 · troubleshoot · [x] confirmed
集群里的 Service 越建越多，Service 可用的 IP 快用完了，能不能不重建集群再加一段 IP？
- 2 tasks/network/extend-service-ip-ranges.md 扩展 Service IP 范围
- 1 tasks/network/reconfigure-default-service-ip-ranges.md 重新配置 Kubernetes 默认的 ServiceCIDR

## q375 · identifier · [x] confirmed
Kubernetes 的哪些特性对 Linux 内核版本有最低要求，比如 PSI 指标和某些 Pod sysctl 各要求哪个版本？
- 2 reference/node/kernel-version-requirements.md Linux 内核版本要求

## q376 · term · [x] confirmed
Job 的 Indexed 完成模式是什么，每个 Pod 怎么知道自己该处理第几份任务？
- 2 concepts/workloads/controllers/job.md Job
- 1 tasks/job/indexed-parallel-processing-static.md 使用索引作业完成静态工作分配下的并行处理

## q377 · identifier · [x] confirmed
怎么用 securityContext.windowsOptions.runAsUserName 指定 Windows 容器以哪个用户身份运行？
- 2 tasks/configure-pod-container/configure-runasusername.md 为 Windows 的 Pod 和容器配置 RunAsUserName

## q378 · troubleshoot · [x] confirmed
kubeadm init 成功了，可 coredns 的 Pod 一直停在 Pending，这是为什么？
- 2 setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md 对 kubeadm 进行故障排查
- 1 setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md 使用 kubeadm 创建集群

## q379 · paraphrase · [x] confirmed
不登录到控制面所在的机器，能不能直接查看某个组件当前生效的启动参数和运行状态？
- 2 reference/instrumentation/zpages.md Kubernetes z-pages

## q380 · term · [x] confirmed
调度构建块 API 是什么，workloadbuilder 库怎么帮控制器从工作负载生成 PodGroup？
- 2 concepts/workloads/workload-api/workloadbuilder.md 调度构建块 API 与 workloadbuilder 库
- 1 concepts/workloads/workload-api/_index.md Workload API

## q381 · howto · [x] confirmed
怎么不重建 Pod，直接调整 Pod 级别的 CPU 和内存资源？
- 2 tasks/configure-pod-container/resize-pod-resources.md 调整分配给 Pod 的 CPU 和内存资源
- 1 tasks/configure-pod-container/resize-container-resources.md 调整分配给容器的 CPU 和内存资源
- 1 tasks/configure-pod-container/assign-pod-level-resources.md 分配 Pod 级别 CPU 和内存资源

## q382 · paraphrase · [x] confirmed
一个请求发到 API 服务器以后，要依次过哪几道关，才能真正改动集群里的对象？
- 2 concepts/security/controlling-access.md Kubernetes API 访问控制
- 1 reference/access-authn-authz/authentication.md 用户认证
- 1 reference/access-authn-authz/authorization.md 鉴权
- 1 reference/access-authn-authz/admission-controllers.md Kubernetes 中的准入控制

## q383 · paraphrase · [x] confirmed
Pod 申请了 DRA 设备以后，从调度到容器真正拿到设备，中间调度器和 kubelet 各做了什么？
- 2 concepts/resource-management/dynamic-resource-allocation/how-dra-works.md DRA 的工作原理
- 1 concepts/resource-management/dynamic-resource-allocation/_index.md 动态资源分配

## q384 · identifier · [x] confirmed
审计日志里的 authorization.k8s.io/decision 和 pod-security.kubernetes.io/audit-violations 注解分别记录什么？
- 2 reference/labels-annotations-taints/audit-annotations.md 审计注解
- 1 tasks/debug/debug-cluster/audit.md 审计

## q385 · term · [x] confirmed
临时容器是什么，它和普通容器有什么不同，为什么不能用它来跑应用？
- 2 concepts/workloads/pods/ephemeral-containers.md 临时容器
- 1 tasks/debug/debug-application/debug-running-pod.md 调试运行中的 Pod

## q386 · identifier · [x] confirmed
投射卷里的 serviceAccountToken 来源怎么写，audience 和 expirationSeconds 分别是做什么的？
- 2 concepts/storage/projected-volumes.md 投射卷
- 1 tasks/configure-pod-container/configure-service-account.md 为 Pod 配置服务账号

## q387 · paraphrase · [x] confirmed
要在整个集群推行 Pod 安全标准，推荐怎么一步步来，才不会一下子把现有的应用都拦掉？
- 2 setup/best-practices/enforcing-pod-security-standards.md 强制实施 Pod 安全性标准
- 1 concepts/security/pod-security-admission.md Pod 安全性准入

## q388 · paraphrase · [x] confirmed
集群里装了 DRA 驱动，日常维护、升级驱动和腾空节点时要注意什么？
- 2 concepts/cluster-administration/dra.md 集群管理员使用动态资源分配的良好实践

## q389 · troubleshoot · [x] confirmed
给 CRD 写的 CEL 校验规则被 API 服务器拒绝，说估算的成本超过了限制，该怎么改？
- 2 reference/using-api/cel.md Kubernetes 中的通用表达式语言
- 1 tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md 使用 CustomResourceDefinition 扩展 Kubernetes API

## q390 · howto · [x] confirmed
怎么配置 CoreDNS，让公司内部的某个域名转发到指定的 DNS 服务器去解析？
- 2 tasks/administer-cluster/dns-custom-nameservers.md 自定义 DNS 服务
- 1 concepts/services-networking/dns-pod-service.md Service 与 Pod 的 DNS

## q391 · howto · [x] confirmed
怎么给 Pod 配一个 emptyDir 卷，让容器重启以后写进去的文件还在？
- 2 tasks/configure-pod-container/configure-volume-storage.md 配置 Pod 以使用卷进行存储
- 1 concepts/storage/volumes.md 卷

## q392 · term · [x] confirmed
云原生安全把应用的生命周期分成哪几个阶段，每个阶段主要防什么？
- 2 concepts/security/cloud-native-security.md 云原生安全和 Kubernetes
- 1 concepts/security/security-checklist.md 安全检查清单

## q393 · troubleshoot · [x] confirmed
删除一个对象以后它一直停在 Terminating，元数据里还挂着 finalizers，这是怎么回事？
- 2 concepts/overview/working-with-objects/finalizers.md Finalizers
- 1 concepts/overview/working-with-objects/owners-dependents.md 属主与附属

## q394 · identifier · [x] confirmed
Kubernetes 官方支持哪些语言的客户端库，比如 Go 的 client-go 和 Python 的客户端库？
- 2 reference/using-api/client-libraries.md 客户端库
- 1 reference/using-api/_index.md API 概述

## q395 · howto · [x] confirmed
怎么把一个 OCI 镜像里的内容当作只读卷挂进 Pod 里使用？
- 2 tasks/configure-pod-container/image-volumes.md Pod 使用镜像卷
- 1 concepts/storage/volumes.md 卷

## q396 · term · [x] confirmed
Windows 容器的网络有哪几种网络模式，Windows 节点上的 Service 和网络有哪些限制？
- 2 concepts/services-networking/windows-networking.md Windows 网络
- 1 concepts/windows/intro.md Kubernetes 中的 Windows 容器

## q397 · term · [x] confirmed
kubelet 的同步循环是怎么工作的，pod worker 和 SyncPod 各负责什么？
- 2 reference/node/kubelet-sync-loop.md Kubelet 同步循环

## q398 · identifier · [x] confirmed
有哪些环境变量会影响 kubectl 的行为，比如 KUBECONFIG 和 KUBECTL_PORT_FORWARD_WEBSOCKETS？
- 2 reference/kubectl/kubectl.md kubectl
- 1 reference/kubectl/_index.md 命令行工具（kubectl）

## q399 · troubleshoot · [x] confirmed
手动创建的几个 Pod 刚建好就被删掉了，集群里正好有个 ReplicaSet 的选择算符能匹配它们的标签，两者有关系吗？
- 2 concepts/workloads/controllers/replicaset.md ReplicaSet

## q400 · identifier · [x] confirmed
Kubernetes 内置了哪些证书签名者，kubernetes.io/kube-apiserver-client 和 kubernetes.io/kubelet-serving 分别签发什么证书？
- 2 reference/access-authn-authz/certificate-signing-requests.md 证书和证书签名请求
- 1 tasks/tls/certificate-issue-client-csr.md 使用 CertificateSigningRequest 为 Kubernetes API 客户端颁发证书

## q401 · paraphrase · [x] confirmed
Secret 怎么用才更安全，比如怎么做到只让 Pod 里真正需要它的那个容器读到？
- 2 concepts/security/secrets-good-practices.md Kubernetes Secret 良好实践
- 1 concepts/configuration/secret.md Secret

## q402 · identifier · [x] confirmed
kubelet 会自动给节点打上哪些标签，比如 kubernetes.io/hostname 和 topology.kubernetes.io/zone？
- 2 reference/node/node-labels.md 由 kubelet 填充的节点标签
- 1 reference/labels-annotations-taints/_index.md 常用的标签、注解和污点

## q403 · term · [x] confirmed
Kubernetes 集群里要用到哪些证书，哪些组件用服务器证书、哪些用客户端证书？
- 2 setup/best-practices/certificates.md PKI 证书和要求

## q404 · howto · [x] confirmed
怎么通过设备插件让 Pod 申请 GPU，集群里有不同型号的 GPU 时又怎么指定用哪种？
- 2 tasks/manage-gpus/scheduling-gpus.md 调度 GPU
- 1 concepts/extend-kubernetes/compute-storage-net/device-plugins.md 设备插件

## q405 · paraphrase · [x] confirmed
不想自己搭建和维护集群，有哪些经过认证的现成云上方案可以直接用？
- 2 setup/production-environment/turnkey-solutions.md Turnkey 云解决方案

## q406 · howto · [x] confirmed
怎么调用 kubelet 的 Checkpoint API，给正在运行的容器做一个检查点？
- 2 reference/node/kubelet-checkpoint-api.md Kubelet Checkpoint API

## q407 · troubleshoot · [x] confirmed
kubelet 加了 --cloud-provider=external 以后，新节点一直带着 node.cloudprovider.kubernetes.io/uninitialized 污点，普通 Pod 调度不上去，为什么？
- 2 tasks/administer-cluster/running-cloud-controller.md Kubernetes 云管理控制器
- 1 concepts/architecture/cloud-controller.md 云控制器管理器

## q408 · troubleshoot · [x] confirmed
删除一个 LoadBalancer 类型的 Service，它却在删除中停了好一会儿，元数据里挂着 service.kubernetes.io/load-balancer-cleanup，这是在等什么？
- 2 tasks/access-application-cluster/create-external-load-balancer.md 创建外部负载均衡器
- 1 concepts/overview/working-with-objects/finalizers.md Finalizers

## q409 · howto · [x] confirmed
CRD 要同时提供 v1beta1 和 v1 两个版本，新旧版本的对象之间怎么转换？
- 2 tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md CustomResourceDefinition 的版本
- 1 tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md 使用 CustomResourceDefinition 扩展 Kubernetes API

## q410 · troubleshoot · [x] confirmed
在 kube-apiserver 上打开了某个特性门控，可这个功能还是没生效，还漏了什么？
- 2 tasks/administer-cluster/configure-feature-gates.md 启用或禁用特性门控
- 1 reference/command-line-tools-reference/feature-gates/index.md 特性门控
