
# 政治

土地革命是从根本上摧毁中国封建制度根基的社会大变革；
游击战是“外线单独” + “大规模”

新民主主义时期社会阶级构成：工农小民

六六结合，七大飞跃，五六结合，改革飞跃
第二次结合还没完成，不断持续

红星冈本，
- 红色武装割据井冈山

趋于成熟：两党三论改造政府
继续发展：两论两在一关于

# 英语
。**in ... terms 是极高频固定搭配，意思是“从……角度来看 / 就……而言 / 在……层面上”**。

`national`（**全国性的**），不是全球性，国际性！

翻译注意，动名词的修饰，到底是修饰一个还是两个，A and B doing.... 
一般来说，其实是 A 与 B 都 doingxx

are urged to do 这种词，是被动语态，老是相成主动的

# 数学

![[_attachments/image/Pasted image 20261212141203.jpeg]]

有原函数，可能有震荡间断点，不能有其他间断点，

可积，是不能有无界简断点，包括无界震荡，其他的情况都可以

1. **$f(x)$ 连续**：满级老大哥 $\implies$ **既有原函数，又可积**。
2. **$f(x)$ 有第一类间断点（可去/跳跃，有限个）**：**必无原函数**，但**可积**！（专门用来否定“可积 $\implies$ 有原函数”）。
3. **$f(x)$ 有无穷间断点**（如 $\frac{1}{x}$）：**既无原函数，也不可积（因为无界）**！
4. **$f(x)$ 有振荡间断点**：
   * 有界振荡（如 $F(x) = x^2 \sin\frac{1}{x}$ 的导数）：**有原函数，且可积**；
   * 无界振荡（如 $F(x) = x^2 \sin\frac{1}{x^2}$ 的导数）：**有原函数，但不可积（因为无界）**！（专门用来否定“有原函数 $\implies$ 可积”）。





![[_attachments/image/Pasted image 20261210114524.jpeg]]
弧长公式


以后只要看到级数通项里带有 **$n \cdot (\text{某式子})$** 且下限是 **$n=0$**：

* 第一步条件反射先把 $n=0$ 代进去看一眼，只要不是 $\infty$，第 $0$ 项直接是 $0$，立刻把下限改成 **$n=1$**。
* 这也直接决定了后面套 $\frac{\text{首项}}{1 - \text{公比}}$ 时，**首项是 $n=1$ 的那一项**（也就是图里写的 $-\frac{1}{8}$），而不是 $n=0$ 时的 $-\frac{1}{2}$。



![[_attachments/image/Pasted image 20261209211935.jpeg]]



* 极坐标面积：扇形微元 $\mathrm{d}S = \frac{1}{2}r^2\,\mathrm{d}\theta$
* 参数方程面积：直接对 $\int_{x_{\text{小}}}^{x_{\text{大}}} |y|\,\mathrm{d}x$ 做换元（下限对 $x_{\text{小}}$，上限对 $x_{\text{大}}$）
* 旋转体侧面积：周长乘弧微分 $\mathrm{d}S = 2\pi R\,\mathrm{d}s$，其中 $\mathrm{d}s = \sqrt{(\mathrm{d}x)^2 + (\mathrm{d}y)^2}$

>    ![[_attachments/image/Pasted image 20261109214848.jpeg]]
>    
>    ![[_attachments/image/Pasted image 20261109214914.jpeg]]

![[_attachments/image/Pasted image 20261209103804.jpeg]]

 $A_{m\times \mathbf{n}} B_{\mathbf{n}\times p} = O$，立刻写下公共维度 $n$ 控制的秩不等式：
$$r(A) + r(B) \le n$$


![[_attachments/image/Pasted image 20261208214742.jpeg]]

![[_attachments/image/Pasted image 20261208214636.jpeg]]

函数的绝对值可导，一定注意在函数值等于 0 的那处，导数值必须为 0

合同充要条件，两者惯性指数相同

![[_attachments/image/Pasted image 20261208112129.jpeg]]

tan 的积分，-ln|cosx|
sex 的积分，ln|secx+tanx|
cscx 的积分，ln|cscx-cotx|
![[_attachments/image/Pasted image 20261208105939.jpeg]]

![[_attachments/image/Pasted image 20261208110240.jpeg]]

![[_attachments/image/Pasted image 20261208111023.jpeg]]


![[_attachments/image/Pasted image 20261210113306.jpeg]]
4
见到积分区间为 $(0, +\infty)$，被积函数含 $\ln x$ 且分母为 $1+x^2$（或 $1+x^4$ 等关于倒代换对称的结构），条件反射直接用**倒代换 $x = \frac{1}{t}$**。
   下面这个结论直接背死，考场省 1 分钟：
   $$\int_0^{+\infty} \frac{\ln x}{1+x^2}\,\mathrm{d}x = 0$$


A正定充要条件，有
存在可逆矩阵 C，使得 A=CC 转
$A^T A$ 正定充要条件有，
- 对任意 $x \neq 0$，有 $x^T (A^T A) x = (Ax)^T (Ax) = \Vert{}Ax\Vert{}^2 \ge 0$。
- 要想它严格 $> 0$，就必须保证 $Ax \neq 0$（即 $Ax = 0$ 只有零解），这刚好等价于 **$A$ 列满秩（$r(A) = n$）**。


A，B 均为正交矩阵，AB 和BA 也是



# 408


PV 大题，
Cache 大题，
IO 计算/总线计算，
计网大题（直接用湖科大）
代码题

## 考前看
反码求和
ALOHA 们


奇偶校验，CRC 校验，海明码
检错 d>=e+1，纠错，d>=2t+1, 又纠又检，d>=e+t+1 (e>t)

还没被位数 2^k>n+k+1，数据 n 位，校验位 k 位

成组链接，红黑树，十字链表，外排+败者树，
dijkstra 规范流程与代码

## DS

B 树的插入和删除都可能**连锁传递**，平衡二叉树只有删除可能

|   |   |   |
|---|---|---|
|遍历方式|某子树**第一个**被访问的结点|某子树**最后一个**被访问的结点|
|**先序**（根左右）|**该子树的根结点**|沿“有右走右，无右走左”到底的**叶子结点**|
|**中序**（左根右）|最左下结点（无左孩子）|最右下结点（无右孩子）|
|**后序**（左右根）|沿“有左走左，无左走右”到底的**叶子结点**|**该子树的根结点**|
每种遍历都是由 3 个动作排成的序列，**找“第一个”就顺着序列从左往右看，找“最后一个”就倒着从右往左看**：

1. **先序：`根` - `左` - `右`**
   * **第一个**（看第 1 位）：排第 1 的直接就是 **`根`**，不用往下钻 $\implies$ **该子树的根结点**。
   * **最后一个**（从右往左看：`右` $\leftarrow$ `左` $\leftarrow$ `根`）：最后才轮到 `右`，右为空才退而求其次轮到 `左`，只有左右都空才能轮到叶子停下 $\implies$ **“有右走右，无右走左”到底的叶子**。

2. **后序：`左` - `右` - `根`**
   * **第一个**（从左往右看：`左` $\to$ `右` $\to$ `根`）：最先执行 `左`，左为空才退而求其次执行 `右`，直到无路可走才停下访问第 1 个结点 $\implies$ **“有左走左，无左走右”到底的叶子**。
   * **最后一个**（看最后 1 位）：排最后的直接就是 **`根`** $\implies$ **该子树的根结点**。

3. **中序：`左` - `根` - `右`**（最特殊：因为 `根` 夹在中间挡住了拐弯）
   * **第一个**（从左往右看：`左` $\to$ `根`）：先往 `左` 走；一旦**没有左孩子**，下一步立刻轮到 **`根`**（自己被访问），**不会拐进右子树** $\implies$ **一直往左走，无左孩子就停（最左下结点，不一定是叶子）**。
   * **最后一个**（从右往左看：`右` $\leftarrow$ `根`）：最后执行 `右`；一旦**没有右孩子**，它本身就是这一步的最后结点 $\implies$ **一直往右走，无右孩子就停（最右下结点，不一定是叶子）**。


树的遍历延申题
比如中序前序，各有相邻的序列，
或者俩个序列相同，卡特兰数等
包括如何举例能覆盖掉各种情况，

PRIM 算法，dijkstra

归并排序很契合链表

使用 B 树
* **武器 1（连不等式）**：$2 \cdot \lceil m/2 \rceil^{h-1} \le N + 1 \le m^h$
* **武器 2（底层指针向上配对）**：从 $N + 1$ 出发，逐层 $\lceil \cdot / m \rceil$ 直到出现 $1$，把除 $N+1$ 外的结果求和
  

快排 Partition 里必须是 low < high, 如果改成 while (low <= high),- 指针没有发生任何移动，导致**死循环**！;A[high] >= pivot（带等号）!

利用二分查找把比较次数从 𝑂(𝑛2) 强制降低到 𝑂(𝑛log2⁡𝑛)，但无法改变元素后移的物理代价，总时间复杂度依然是 𝑂(𝑛2)。

**建堆是 O (n) 不是 O (n log n)**  
堆排序 = O (n) 建堆 + n 次 O (log n) 删堆顶 = O (n log n)


【比较次数】与初始序列的状态完全无关的，简单选择，折半插入

**一堆乌龟选基友**
堆，归并，选择，基数
与初试序列无关

希尔排序，一定记得，比如说 d=5，是 36, 21, 58, 12, 7, 21∗, 44, 90, 3, 15, 66  
那是 36，再数 5 个，21* ，66 是和 36 一组的。我之前是从 36 数，36 还算了一个，以为 7 和 36 一组


堆，**插入新元素**，
- 沿途被它挤下来（往下挪了一格）的那些老父节点，**天然都比下面的老子孙小（小根堆）或大（大根堆），一步都不需要往下看、一次都不需要额外比较！**

**删除堆顶 / 建初堆（向下调整 / 下坠 SiftDown）**：
* **全场也只有【当前被调整的那 1 个元素】在沿着一条分支一路往下掉！**
   * 沿途被它换上去的那个孩子，因为我们是先让“左孩子和右孩子 PK 了一次，挑出了**更小**的那个孩子”换上去当新爸爸的，所以换上去的那个孩子不仅比原来的小，还比另一个兄弟（以及另一个兄弟的所有后代）都小！所以**被换上去的孩子以及另一侧没动的分支，一次都不需要额外比较！**
   * 所以：每往下掉 $1$ 层，**最多只发生 $2$ 次比较**（左孩子和右孩子比 $1$ 次 + 当前下坠元素和胜出的孩子比 $1$ 次；若该层只有 1 个左孩子，则只比 $1$ 次）。
**“换下去之后还要继续往下比”，**在**“自底向上原地建初堆**的过程



## OS

检查用户 I/O 请求的合法性
正是驱动程序干的

记录型信号量，有记录**整数值 value** + 阻塞队列，就是常说的 PV，
条件型很简单，那么只要调用 wait 必阻塞

文件连续分配同样以块为单位，因此最后一块也有内部碎片；但它要求所有块相邻，空闲块被切碎后就会出现外部碎片

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 286" width="100%" role="img" aria-label="CPU用户态与内核态双向切换机制对比图">
  <defs>
    <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--danger, #dc2626)" />
    </marker>
    <marker id="arr-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--success, #16a34a)" />
    </marker>
  </defs>

  <text x="16" y="24" font-size="14" font-weight="bold" fill="currentColor">CPU 模式切换的两个方向：提权靠硬件自动，降权才靠特权指令</text>

  
  <rect x="270" y="42" width="200" height="42" rx="8" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.5" />
  <text x="370" y="68" font-size="14" font-weight="bold" text-anchor="middle" fill="currentColor">用户态（目态）</text>

  
  <rect x="270" y="184" width="200" height="42" rx="8" fill="var(--accent, #2563eb)" fill-opacity="0.12" stroke="var(--accent, #2563eb)" stroke-width="1.6" />
  <text x="370" y="210" font-size="14" font-weight="bold" text-anchor="middle" fill="var(--accent, #2563eb)">内核态（管态）</text>

  
  <rect x="16" y="94" width="244" height="82" rx="6" fill="var(--danger, #dc2626)" fill-opacity="0.08" stroke="var(--danger, #dc2626)" stroke-width="1.4" />
  <text x="138" y="114" font-size="12" font-weight="bold" text-anchor="middle" fill="var(--danger, #dc2626)">提权：只能由【硬件】自动完成</text>
  <text x="138" y="133" font-size="11" text-anchor="middle" fill="currentColor">中断 / 异常 / 陷入触发硬件隐指令</text>
  <text x="138" y="150" font-size="11" text-anchor="middle" fill="currentColor">硬件直接置 PSW 为内核态</text>
  <text x="138" y="167" font-size="11" font-weight="bold" text-anchor="middle" fill="var(--danger, #dc2626)">（此时在用户态，无权执行特权指令）</text>

  <path d="M 270 63 L 138 63 L 138 92" fill="none" stroke="var(--danger, #dc2626)" stroke-width="1.6" marker-end="url(#arr-red)" />
  <path d="M 138 176 L 138 205 L 268 205" fill="none" stroke="var(--danger, #dc2626)" stroke-width="1.6" marker-end="url(#arr-red)" />

  
  <rect x="480" y="94" width="244" height="82" rx="6" fill="var(--success, #16a34a)" fill-opacity="0.08" stroke="var(--success, #16a34a)" stroke-width="1.4" />
  <text x="602" y="114" font-size="12" font-weight="bold" text-anchor="middle" fill="var(--success, #16a34a)">降权：OS【软件】执行特权指令</text>
  <text x="602" y="133" font-size="11" text-anchor="middle" fill="currentColor">内核代码执行 IRET 等特权指令</text>
  <text x="602" y="150" font-size="11" text-anchor="middle" fill="currentColor">主动修改 PSW 切回用户态</text>
  <text x="602" y="167" font-size="11" font-weight="bold" text-anchor="middle" fill="var(--success, #16a34a)">（你记的“特权指令写 PSW”在这里）</text>

  <path d="M 470 205 L 602 205 L 602 178" fill="none" stroke="var(--success, #16a34a)" stroke-width="1.6" marker-end="url(#arr-green)" />
  <path d="M 602 94 L 602 63 L 472 63" fill="none" stroke="var(--success, #16a34a)" stroke-width="1.6" marker-end="url(#arr-green)" />

  
  <rect x="16" y="242" width="708" height="32" rx="5" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1" />
  <text x="370" y="262" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">408 划界标准：硬件完成 = 未进程序前“中断隐指令”自动干；软件完成 = 进程序后由代码（含特权指令）干</text>
</svg>

| **主存页表状态**                | **TLB 中同虚页（相同 Tag + 组号）允许的状态**                           | **绝对不可能出现的状态**                              |
| ------------------------- | -------------------------------------------------------- | ------------------------------------------- |
| **`P = 0`**（不在内存）         | 不在 TLB 中；或在 TLB 中但 **`V = 0`**（此时 PPN 任意残留均可）            | **`V = 1`**（无论 PPN 是多少）                     |
| **`P = 1, PPN = X`**（在内存） | 不在 TLB 中；或 **`V = 0`**（PPN 任意）；或 **`V = 1` 且 `PPN = X`** | **`V = 1` 且 `PPN ≠ X`**                     |
| **未提及的其他虚页**（不同 Tag）      | `V = 0` 或 `V = 1` 均有可能                                   | 仅当单进程且明确“无页面共享”时，不可与已知 `P = 1` 的页共享同一 `PPN` |

**磁盘初始化**本身就包含 3 个步骤：**① 低级格式化（物理格式化）→ ② 磁盘分区 → ③ 逻辑格式化**。它和“开机时的 OS 初始化”不是并列关系，而是完全不同阶段的事。
 把超级块、inode 区、空闲块位示图、根目录写入磁盘，这是**逻辑格式化**（磁盘初始化的第 3 步）
开机重复的是**系统引导 + OS 在内存中的初始化**

- PBR 引导程序在活动分区的文件系统中找到 **OS 内核（含初始化程序）**，将其从磁盘读入**内存**，然后把 CPU 控制权交给 OS 内核。

 在**内存**中分配并**填写中断向量表**，执行特权指令向 IDTR 写入向量表首地址；
		
- 初始化内存管理表（页表、空闲页框表）、进程表、就绪队列、系统打开文件表；
	
- 初始化设备驱动与硬件控制器；
	
- **挂载根文件系统**：把磁盘上早已存在的超级块、根目录 inode 等信息**读入内存**（是“读进内存”，不是“格式化重写磁盘”！）；
	
- 创建第一个进程，切换至用户态，开机完成。
		



动态分区没有内部碎片

PV 操作模板与训练
先 while 再检查，无法互斥，
Peterson 的 flag 和 turn 颠倒，则无法互斥
改成 turn 自己，不改 while（即 turn 方向改写错）无法互斥

软件实现方法全部在 while () 死循环里空转（忙等），**全部【不满足】让权等待**！（其中只有 Peterson 算法满足前三条：空闲让进、忙则等待、有限等待）。

PV 操作都是记录型信号量，

同步，空忙线圈，
死锁必要条件，请吃不逊

> 看到选项里有 $O(m^2 n)$ 和 $O(m n^2)$ 时，千万别选错谁带平方！
> 记住：**是在 $n$ 个【进程】里一轮轮回头找安全序列，所以是【进程数 $n$ 】带平方，资源种类 $m$ 只是一次性按列比对，是 1 次方，即 $O(m n^2)$！**


在**系统开机初始化**（以及后续加载设备驱动）时，由 **OS 把各个中断服务程序的入口地址填入内存中的中断向量表**，并执行特权指令把表的首地址写入**中断向量表基址寄存器**（如 x86 的 IDTR）
## CO

 * 问 **MAR 位数** 或 **PC 位数** $\implies$ 严格由 **主存地址空间（最大可寻址范围）** 决定；

**浮点数是否发生真正溢出，唯一取决于阶码是否溢出，不取决于尾数是否溢出**

给你“尾数双符号位出现 01，说明浮点数已溢出”让你判断对错——**错！**

出现 01. xxx 或 10. xxx
只是“尾数溢出”，右规 1 次即可修复
只有当刚才那一步**“阶码

```
+1+1
```

”导致阶码超出了允许的最大范围（阶码上溢）**时，才算最终的浮点数溢出（触发溢出中断）。只要阶码没爆，整个结果就完全合法。

![[_attachments/image/Pasted image 20261211160359.jpeg]]


左规右规，是小数点不变，数字在移动! 左规可以多次，在加减法中，右规最多一次!


Flash，小页读写，大块擦
超标量处理器采用的是**动态多发射**，**硬件动态调度**
**VLIW = 编译器静态调度**。

## CN

*问“该设备互连的网络，哪些层协议可以不同 / 必须相同？”**
> >     *   **$< N$ 的层（设备工作层以下）：可以不同**（因为设备会把这些层拆了重装，从而屏蔽底层异构性）。
> >     *   **$\ge N$ 的层（设备工作层及主机间的更高层）：必须相同**

| **术语**      | **所属层次** | **标准最大值**            | **是否包含本层首部？**                           | **记忆锚点**                       |
| ----------- | -------- | -------------------- | --------------------------------------- | ------------------------------ |
| **以太网数据帧**  | 数据链路层    | **$1518\,\text{B}$** | **包含**（$14\text{B}$ 首部 $+ 4\text{B}$ 尾） | 完整物理帧（不含 $8\text{B}$ 前导码）      |
| **MTU**     | 数据链路层    | **$1500\,\text{B}$** | **不包含** MAC 首尾                          | 链路层货箱内径 $=$ **IP 数据报总长**       |
| **IP 数据报**  | 网络层      | **$1500\,\text{B}$** | **包含**（$20\text{B}$ IP 首部）              | 去掉 IP 首部后剩 $1480\,\text{B}$ 载荷 |
| **TCP 报文段** | 传输层      | **$1480\,\text{B}$** | **包含**（$20\text{B}$ TCP 首部）             | 整个 TCP 单元的总长度                  |
| **MSS**     | 传输层      | **$1460\,\text{B}$** | **不包含** TCP 首部                          | **特例！** 专指 TCP 的纯数据载荷上限        |
|             |          |                      |                                         |                                |
|             |          |                      |                                         |                                |




IPV6，没分片，没校验和

662N4，MTU 是 1500，有效载荷长度不含基本首部 40B（而 IPV4 含的）

插 VLAN 的 Tag，插在源 MAC 地址（Source MAC）和类型字段（Type）之间。
Access 端口，Trunk 端口

![[_attachments/image/Pasted image 20261209160119.jpeg]]

![[_attachments/image/Pasted image 20261209160123.jpeg]]