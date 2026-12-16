# 公开报告时间与可用性语义

## 报告抓取时间可为空

`get_case(report_view="operator" | "investigation")` 保持报告 schema_version=1，
观测行 `fetched_at` 可为 null。`fetched_at_basis=submission_time_fallback` 时，公开
报告返回 `fetched_at: null`，保留 `recorded_at` 为本地提交时间；不得用近似符号把
提交时间称为抓取时间。抓取时间未记录。

`caller_reported` 保留调用者提供的 fetched_at，属于调用者声明，未独立验证。
旧记录没有 basis 时保留原值及空来源，不推断时钟或已核状态；旧 recorded_at 也可为
null。brief 只有 ID/grade，没有观测正文。

仅修正公开报告投影。原证据存储、存储 fetched_at 必填约束、提交参数、加载、ID、
分级均保持。假定报告 fetched_at 恒为字符串的消费者需接受 null，显示抓取未知；
recorded_at 只标提交时间。不从提交时刻还原抓取时刻；只有源或宿主真实提供调用
区间时才可引用。

## 声明的可用性作用域

get_case_readiness 和 plan_case 均返回 availability_scope：

| 字段 | 含义 |
| --- | --- |
| basis | 省略 available_skills 时为 catalog_assumed，否则为 caller_reported。 |
| reported_skills | 目录模式为 null；显式清单原样保留，包括空清单。 |
| host_reachability | unknown；目录和调用者清单均不执行真实宿主探测。 |

既有 available、类别、ceiling、路由/来源计数在该声明范围下计算。目录可用不证明
工具已接本宿主；调用者清单不验证安装、部署、权限或健康。原降级路径与主来源保持
区分。compute 仍要求虚拟化状态和指标/异常，不新增日志必需类。

LI 范围问题使用有边界的清单证据和宿主暴露工具：已配 LI 但无 LI 工具表示此处
不可用；无部署证据表示部署未知；暴露 LI 工具只证明可调用面，更多结论待实际读取。
沉默不能验证这些表述。用后续针对性夹具检验元数据理解，不重复全轮基础设施调查。
