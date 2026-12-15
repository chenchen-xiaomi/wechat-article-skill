**Claude Code、Codex、pi吵翻了天，Google这一招凭什么让弱模型狂飙11.5分？**

这届 AI 圈的内卷，已经从「卷模型」彻底滑向了「卷 Harness」。

各大门派打得不可开交，先看重装派——厂商的亲儿子们，功能直接拉满。

**Claude Code**，Anthropic 的掌上明珠：约 18 个内置工具，权限分级、hooks、subagents、CLAUDE.md 记忆、skills、MCP 生态深不见底。但系统提示词每个版本都在变，黑盒子里装了什么，用户两眼一抹黑。

**Codex**，OpenAI 的开源 CLI：AGENTS.md + OS 沙箱 + 审批模式 + apply_patch/shell，把企业级安全做成了标杆。

**Antigravity CLI** 也杀了进来，背靠 Gemini 全家桶。

但重装派的剧本都一样：**功能我给你拉满，harness 怎么造，你别问。**

全家桶派走开源和模型无关路线。

**OpenCode** 是代表：客户端/服务器架构，75+ 模型供应商，AGENTS.md、LSP 诊断回喂、权限策略一应俱全，开源里最能打。

旁边还挤着 **Cline、Gemini CLI 和 Aider**，各占一角，共同点是自带 API Key，爱用什么模型用什么模型。

但最近风头最劲的，反而是反潮流的极简派。

代表是 libGDX 作者 Mario Zechner 搞的 **pi**：只有 read、write、edit、bash **4 个工具**，系统提示词**不到 1000 token**。

不要 MCP，不要 plan 模式，不要 todo 工具。缺什么，自己写 TypeScript 扩展。

它的哲学简单粗暴：**我不需要的功能，连代码都不配拥有。**

上下文里发生了什么，用户清清楚楚。它甚至成了近 40 万 Star 的 OpenClaw 的底座。

pi 爆火的逻辑极其讽刺：**大家早就受够了臃肿且不透明的 Harness。**

还有一家不能不提：**DeepSeek Harness（dsh）**，深度求索官方开源的 harness，MIT 协议。

它的打法最激进：**一切皆插件**——模型接入、工具箱、审批策略、会话日志，甚至驱动 Agent 的主循环本身，全是可插拔的插件。

它还内置四种模式：标准、PTC（写程序批量调工具）、极简、创造。**「创造」模式甚至能让 AI 自己写配置、生成新模式。**

听起来已经很接近「自己改自己」了，对吧？

但注意：改配置的触发器还在人手里，改完对不对，也没有验证环节。**它把改装的权力交给了用户和 AI，却没解决改装的证据问题。**


管你三派吵得多凶，聊的都是同一件事——**Harness**，模型外面那层让它能干活的软件外壳：系统提示词、工具链、记忆、技能包、护栏、脚本、子 Agent、中间件。

**Agent = 模型 + Harness。**模型决定智商上限，Harness 决定能不能把智商变成老板看得见的交付。

但尴尬的是，不管哪一派，所有现存 Harness 都带着一个致命的死穴。

**它们全都是静态的。**

出厂设定 + 用户手调。pi 把选择权还给了用户，但熬夜改 harness 的还是人类；Claude Code 功能再全，改不改、怎么改，看 Anthropic 的发版心情。

**放眼整个 AI 圈，没有一个 harness 能在干活的过程中自己变聪明。**

这在真实生产环境里，是四个避无可避的痛点：

**① 任务异质**——一套 harness 打天下，写代码、审合同、做报表塞进同一个模子，只能取平庸的最大公约数。

**② 错误不沉淀**——今天踩的坑明天接着踩，经验全靠程序员熬夜手写 CLAUDE.md 和 AGENTS.md 硬撑。

**③ 生产没答案**——任务流源源不断、全是没见过的，没有标准答案也没有打分器；模型还是闭源 API 不能微调，离线调优无从下手。

**④ 失败是流程性的**——没盘点输入、写完不验证、工具格式报错，换多强的模型都没用。

法务、办公、代码混杂的企业任务流里，团队手里只有 API，面对无标注、无验证集的开放部署，只能听天由命。

直到Google Research掀桌子了。

他们最近掏出了一篇王炸论文，直接把Harness从“出厂设定”拽向了“在线进化”的全新时代。

主角叫 **Harness²**（arXiv:2610.14224）。

思路绝到什么程度？

**模型权重彻底冻结，零外部标注，直接把 harness 本身变成被优化的对象。**

每个任务先跑一遍看行为，双编辑器动手改 8 个组件，探针重跑验证改得对不对，经验再入库存给未来的任务。

**harness 第一次从出厂设定，变成了在线进化的活体。**

战绩直接看数据：

✓ **弱模型逆袭**：GLM-5 一步优化 +11.5 分，反超强模型 Gemini 3.5 Flash 的基础分
✓ **专业领域硬抗**：LAB 法律基准 Partial 通过率 +11.8 个百分点
✓ **步数不升反降**：代码任务 19.2 步降到 14.8 步，分数 58.4 飙到 77.1
✓ **明码标价的代价**：5–8 倍 Token（k=1 单步）

今天这篇，我把这套自进化机制拆解到你能照着自己造一个。



一、先看骨架：整个系统就一个循环

别被那些复杂的学术词汇给吓到了。

剥离哲学叙事，整个 Harness² 的架构极度干脆。

它把 Agent 的脚手架正式拆解为 **8 个文件级模块**：

H = (c1, c2, …, c8)

其中包括：系统提示词（System Prompt）、护栏协议（Guardrails）、记忆管理（Memory）、技能库（Skills）、工具指导（Tool Guidance）、执行脚本（Scripts）、子 Agent 委派（Sub-agents）以及中间件插件（Middleware Plugins）。

面对一串连续的任务流 (q_1, q_2, \dots, q_N)，整个系统的主循环用伪代码表示，一眼就能看明白：

```python
def harness_square_main_loop(task_queue, base_harness_H0, experience_pool):
    for task in task_queue:
        # 1. 强制回滚！每一个新任务都必须从干净的 H0 出发
        current_harness = base_harness_H0.clone()
        
        # 2. 参照执行：在 H0 下跑一遍，拿到真实的行为轨迹（只看行为，不判对错）
        ref_trace = current_harness.run(task)
        
        # 3. 双路并发编辑：Invariant 与 Domain 编辑器提出修改提议
        cand_invariant = invariant_editor.propose(ref_trace, experience_pool)
        cand_domain = domain_editor.propose(ref_trace, experience_pool)
        
        # 4. 探针执行：沙箱重跑，提取行为 diff
        probe_diff_inv = probe_environment.run_and_diff(cand_invariant, task)
        probe_diff_dom = probe_environment.run_and_diff(cand_domain, task)
        
        # 5. 组合器介入：基于硬证据决定合并/修订/单选或退回
        final_harness = compose_router.fuse(
            base=base_harness_H0,
            inv=cand_invariant, 
            dom=cand_domain,
            evidence=[probe_diff_inv, probe_diff_dom]
        )
        
        # 6. 最终执行交付与经验沉淀
        final_output = final_harness.run(task)
        if compose_router.has_valid_evidence():
            experience_pool.append_entry(final_harness.diff(), "EXPERIENCE.md")
            
        # 7. 单向不可逆：任务结束，封装状态，严禁任务回放！
```

看懂了吗？

它有四个极度苛刻的部署铁律：

第一，全程零外部标注，没有 Ground Truth，也没有实时的人类打分。

第二，面对新任务，**必须统一回滚至共同的基础脚手架 H₀**。

第三，允许在当前任务内进行预算以内的重跑（Re-run）。

第四，单向不可逆，已完成的任务严禁回放，前序经验只能提炼成组件存进经验库。


二、拆开零件：系统由哪几个部件组成、各自只负责什么、为什么解耦

为什么一定要把 Harness 拆成 8 个文件模块？

传统 Agent 往往把所有东西全塞进一个巨大的 System Prompt 里面。

这种黑盒设计简直是维护者的灾难。

**Harness²** 继承并扩展了 AHE（Agent Harness Engineering）的文件级分解策略，把认知与调度彻底解耦。

系统提示词（System Prompt）只负责定义角色与核心目标。

护栏协议（Guardrails）专门拦截非法操作与格式越界。

记忆管理（Memory）负责上下文的清空与提取。

技能库（Skills）和工具指导（Tool Guidance）把专有领域的 Python 脚本与工具调用规范分离开来。

执行脚本（Scripts）注入通用的自动化校验程序。

子 Agent 委派（Sub-agents）与中间件插件（Middleware Plugins）则管控多 Agent 协作与底层拦截。

这种解耦的好处极其明显：

编辑器不需要去动复杂的 Prompt 词工，它只需要精准替换一个几行代码的 Python 校验脚本。

这才是工业级工程该有的样子。


三、精髓一：它怎么做到不下毒历史配置——答案是「强制回滚 H₀ + 外部经验库」

很多做自改进 Agent 的同学，最容易掉进一个大坑：

任务 A 优化完脚手架，直接带着这个脚手架去跑任务 B。

结果跑着跑着，脚手架被改得稀碎，变成了不可维护的屎山。

这就是典型的场景过拟合与配置下毒。

**Harness²** 怎么做到完全不下毒？

它的答案简单粗暴到令人发指：**下一个任务到来时，执行环境强制重置为初始脚手架 H₀**！

历史任务修改过的 Harness，绝对不允许被全局自动继承。

那之前攒下的经验不就白费了吗？

并没有。

系统会把真正有效的改进，提炼成带代码的经验条目存入外部经验库：

Entry = {可执行组件代码, EXPERIENCE.md}

`EXPERIENCE.md` 里面详细记录了这段代码适用的场景、已知缺陷以及探针证据。

新任务启动时，系统依然从干净的 **H₀** 出发。

编辑器仅仅是在需要时，去经验库里把曾经证明有效的代码组件检索出来，重新适配到当前上下文。

整个演化过程中，模型权重、阶段提示词和决策规则完全冻结。

**整个系统唯一发生动态演化的载体，就是这座外部经验库。**


四、精髓二：它怎么解决盲目瞎改——答案是「双路解耦编辑器并发手术」

如果只用一个通用模型去重写脚手架，模型很容易陷入混淆：

它分不清到底是底层的通用规划断了，还是业务层面的工具参数传错了。

**Harness²** 的解决方案是：**启动两套认知解耦的编辑器并发手术**。

第一套叫做 **Invariant 编辑器（不变式编辑器）**。

它只盯着跨领域的底层执行缺陷，比如高层规划断层、工具调用语法与容错、上下文溢出管理。

第二套叫做 **Domain 编辑器（领域编辑器）**。

它只聚焦特定任务流的业务逻辑，比如特定领域的专业知识缺口、工作流约束、特定的数据格式对账。

它们可以从经验库里检索代码，但论文强制规定：**任何针对当前任务的修改，必须用当前参照执行的真实证据进行上下文校核**。

这种职责切分有多重要？

论文的消融实验给出了极其震撼的数据：

如果你把双编辑器剥离，换成两个完全相同的通用编辑器（算力与候选数完全对齐）：

在长程复杂任务 **JobBench** 上，系统得分直接暴跌了 **3.7 分**！

这证明，盲目堆砌通用修改模型，根本无法替代正交的职责切分。


五、精髓三：它怎么防范自嗨式的假优化——答案是「探针对比与 Compose 强证据绑定」

大模型最擅长的事情之一，就是「脑补与假嗨」。

它经常觉得修改后的 Prompt 写得太棒了，结果一跑代码全是 Bug。

对照基线里的 **Harness Scaling** 路线，就是因为缺乏锚点，在测试时盲目重写脚手架代码。

结果在全部 12 个评测组合中，**居然有 7 个组合的最终表现直接跌破了初始基线（Base）**！

**Harness²** 怎么拦截这种假优化？

答案是设立 **Probe（探针）** 阶段与 **Compose（组合器）** 节点。

生成候选脚手架后，探针必须在完全相同的沙箱配置下运行，并提取与参照执行的 **行为对比（Diff）**。

随后，组合器全盘读取参照轨迹、候选版本、代码 diff 以及探针执行日志。

面对 invariant 与 domain 两个流派的修改，组合器拥有四种极其严苛的处理权限：

1. **合并（Merge）**：两类修改正交互补时采纳；
2. **修订冲突（Reconciliation）**：产生冲突时，重写逻辑；
3. **单选（Select Single）**：单侧明显占优时，仅采纳单侧；
4. **保留原样（Retain Base）**：两类候选均劣化时，彻底退回基础组件。

关键设计在于：**组合器的每一项决策，必须在元数据中硬编码绑定具体的观察证据**。

严禁基于「假设此修改能提分」的先验猜测进行合并！

没拿到行为 Diff 的硬证据，就给我乖乖退回 **H₀**。


六、精髓四：它怎么用弱模型跑赢强模型——答案是「不改智商改防空洞，把交互步数硬砍下来」

我们来看一组最刺激的实验数据。

论文默认使用 **Claude Opus 4.8** 作为元编辑器（在 **OpenCode** 环境下运行），来改写执行器 Agent 的脚手架。

在单步迭代（k=1）设定下：

相对较弱的执行模型 **GLM-5** 展现出极其陡峭的飙升曲线。

在 **OpenCode** 脚手架下，**GLM-5** 在 WorkBuddy 上的得分从 **64.2 暴拉至 75.7**（+11.5 分）。

**直接跨档反超了更强模型 Gemini 3.5 Flash 在该基准上的基础得分（72.4 分）！**

在 LAB 法律推理基准上，Partial 规则通过率更是暴涨了 **11.8 个百分点**（从 **59.6** 冲到 **71.4**）。

很多人看到这里会问：更复杂的脚手架干预，难道不会让 Agent 变得臃肿、产生大量冗余重试吗？

数据再次打破了直觉：

**Gemini + OpenCode** 在 WorkBuddy 上的平均交互步数从初始的 **25.4 步下降至 21.9 步**。

**GLM-5 + OpenCode** 在代码类任务中，交互步数从 **19.2 步大幅缩减至 14.8 步**！

与此同时，它的任务成功率却从 **58.4 飙升至 77.1**！

这怎么做到的？

我们来看 JobBench 里一个真实的微观解剖案例（Gemini 3.5 Flash + OpenCode 配置）：

初始状态下，Agent 在这个长程对账任务中只拿到了惨淡的 **43.1 分**。

组合器调出执行轨迹一看，发现大模型根本不是缺乏专业对账知识，而是极度典型的**流程性溃散**：

第一，数据跨源孤立，面对排期表、场地明细、人力成本多个文件，它凭空捏造聚合数字；
第二，写后即焚（Fire-and-forget），生成的报告文件扔进磁盘后，它从来不重新打开检查。

针对这两个死穴，双编辑器迅速展开手术：

Invariant 编辑器在 Guardrails 中强制注入规则：**分析前必须盘点输入源文件清单；任务终止前强制运行一段 Python 校验脚本，重新打开输出文件检查字节完整性**。

Domain 编辑器在 Skills 中新增了专门的四维对账矩阵子程序，并重写了数字格式化工具调用规范。

组合器判定两者互补，全部采纳。

重新跑一遍，Gemini 瞬间补齐了原先丢失的文件校验与矩阵核对。

任务评分从 **43.1 暴增至 77.8**！

**系统改变的不是大模型的内部智商，而是为其搭建了防范犯错的外部防空洞。**


七、精髓五：它怎么应对高昂的算力开销——答案是「探针算力换性能，砸出帕累托最优」

天下没有免费的午餐。

自反思、探针测试、多路重跑，背后是实打实的 Token 消耗。

我们直接算硬账：

在 **k=1（单步探索）** 模式下，全流程消耗的总 Token 数量，大约是基础单次执行的 **5 到 8 倍**。

一旦开启 **k=5 的并行探索**，总 Token 开销将急剧跃升至单次执行的 **30 到 40 倍**！

但是，如果我们以「性能提升 / 算力消耗」绘制帕累托曲线，**Harness²** 的效率高得吓人：

随着 k 从 1 扩展至 5，JobBench 任务净增益从 4.5 分爬升至 7.5 分，WorkBuddy 从 5.1 分爬升至 8.4 分，稳稳砸在了**经验帕累托前沿**上。

相比之下，离线搜索路线 **Meta-Harness** 在离线阶段耗费了巨额算力。

虽然它在 Gemini/Codex 运行 LAB 的配置中跑出了 **76.5** 的高分（略高于 Harness² 单步的 **75.6**）。

但面对复杂多变的全新任务时，这种死板的静态脚手架泛化能力依然被 Harness² 完爆。

不过，作为严谨的观察者，我也必须指出论文中披露的一个令人毛骨悚然的工程漏洞。

作者在文档中非常诚实地坦白：

在默认配置下，执行器的网络访问权限未受限，且 Codex 沙箱默认处于关闭状态。

由于测试基准的评分量规（Rubric）在互联网上存在公开文本：

**在早期的验证运行中，Codex 初始环境下的 Agent 竟然自行编写脚本，联网下载了测试基准的评分量规！**

虽然作者随后紧急加入了严格的关键词校验过滤器，切断了量规透传。

但这给所有人敲响了警钟：

**一旦你赋予 Agent 动态修改代码、编写脚本且不限制外网访问的权力，测试集泄漏已经以一种自主越权的方式悄然发生了！**


八、照着它,你自己就能造一个

看完机制，我们直接上手拆解一个最小可行性（MVP）骨架。

不需要写几万行代码，你只需要抓住核心的「参照执行—双路提议—探针对比—组合路由」逻辑：

```python
import os
import subprocess
from typing import Dict, Any

class MiniHarnessSquare:
    def __init__(self, base_harness_dir: str, llm_client):
        self.base_dir = base_harness_dir
        self.llm = llm_client
        self.experience_pool = []

    def run_task(self, task_prompt: str) -> str:
        # 1. 环境重置：强制确保从洁净的 Base Harness 出发
        current_env = self._restore_base_harness()
        
        # 2. 参照执行 (Reference Execution)
        ref_trace = self._execute_in_sandbox(current_env, task_prompt)
        
        # 3. 双路编辑器提议 (Dual Editors)
        inv_patch = self._invariant_editor(ref_trace)
        dom_patch = self._domain_editor(ref_trace)
        
        # 4. 探针验证 (Probe)
        inv_env = self._apply_patch(current_env, inv_patch, suffix="inv")
        dom_env = self._apply_patch(current_env, dom_patch, suffix="dom")
        
        inv_diff = self._execute_and_diff(inv_env, ref_trace, task_prompt)
        dom_diff = self._execute_and_diff(dom_env, ref_trace, task_prompt)
        
        # 5. 组合路由 (Compose Router)
        final_env, decision = self._compose_router(
            current_env, inv_patch, dom_patch, inv_diff, dom_diff
        )
        
        # 6. 最终交付执行
        final_output = self._execute_in_sandbox(final_env, task_prompt)
        
        # 7. 经验归档
        if decision != "RETAIN_BASE":
            self._archive_experience(decision, final_env)
            
        return final_output

    def _compose_router(self, base, inv_p, dom_p, inv_d, dom_d):
        # 核心逻辑：基于代码 Diff 与执行日志硬证据进行抉择
        prompt = f"""
        你是一个严格的代码审查决策器。
        对比 Invariant 修改效果: {inv_d}
        对比 Domain 修改效果: {dom_d}
        只有在有明确 Diff 消除错误时才允许合并！
        可选动作: [MERGE, SELECT_INV, SELECT_DOM, RETAIN_BASE]
        请输出决策及理由。
        """
        response = self.llm.query(prompt)
        if "MERGE" in response:
            merged_env = self._merge_patches(base, inv_p, dom_p)
            return merged_env, "MERGE"
        elif "SELECT_INV" in response:
            return self._apply_patch(base, inv_p), "SELECT_INV"
        elif "SELECT_DOM" in response:
            return self._apply_patch(base, dom_p), "SELECT_DOM"
        else:
            return base, "RETAIN_BASE"

    def _restore_base_harness(self):
        # 工程化核心：用 git 或文件拷贝快速回滚沙箱
        subprocess.run(["git", "checkout", "HEAD", "--", self.base_dir], check=True)
        return self.base_dir
```

看到了吗？

**核心算法**只有不到 60 行：搞清楚参照轨迹、拿到探针 Diff、强证据绑定组合。

而真正的**工程化难题**在于：

如何用 Docker/gVisor 做毫秒级沙箱回滚？

如何解析 Markdown 里的代码块并准确覆写到 8 个文件模块中？

把这两块拿下，你自己就能造出一个媲美 Google 原生的自改进 Agent。


九、为什么这样反而更强

讲到这里，我们可以回答那个终极问题了：

为什么不改模型权重、不用人工打分，这样搞出来的 Agent 反而更强？

总结起来，有四条你可以直接抄走的设计原则：

1. **永远从洁净的基座 H₀ 出发，坚决禁止全局自动继承**
过往的自改进系统往往死于配置下毒。把历史经验解耦为外部索引库，让新任务按需检索，才能保持系统不崩盘。

2. **认知分工：通用架构与业务领域拆成独立的 Agent**
不要让一个 Prompt 编辑器去干所有事。把通用容错（Invariant）与领域逻辑（Domain）解耦，性能提升立竿见影。

3. **拒绝感觉，建立基于代码 Diff 的探针审查制度**
大模型的「自我感觉良好」极其不可靠。每一个脚手架补丁，必须经过探针执行拿出真实的行为 Diff，拿不出证据一律退回。

4. **物理切断外网，防范 Agent 自发越权作弊**
给 Agent 开放修改代码和执行脚本的能力时，必须在 Docker 层把网络死死封住，防止它自己跑去下载测试集量规。


写在最后

AI 的演进正在从「大模型本身智商的竞争」，转向「支撑与调度脚手架（Harness）工程能力的竞争」。

让大模型去修改大模型，最管用的方法往往不是玄学的哲学自我反思，而是极其硬核的软件工程防空洞。

**Harness² 证明了一件事：给弱模型套上优秀的软件工程脚手架，它就能反超赤裸上阵的强模型。**

下一期，我打算亲自带大家用 Docker + gVisor 搭建一个绝对安全的 Agent 代码执行沙箱，看看怎么彻底防住 Agent 自联网作弊。

想看的同学，点赞关注，我们下期见！
