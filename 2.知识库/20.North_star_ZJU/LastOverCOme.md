
# 英语

`national`（**全国性的**），不是全球性，国际性！

翻译注意，动名词的修饰，到底是修饰一个还是两个，A and B doing.... 
一般来说，其实是 A 与 B 都 doingxx

are urged to do 这种词，是被动语态，老是相成主动的

# 数学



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

## DS
红黑树
并查集
成组链接
十字链表
外排+败者树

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


## OS
PV 操作模板与训练
先 while 再检查，无法互斥，
Peterson 的 flag 和 turn 颠倒，则无法互斥
改成 turn 自己，不改 while（即 turn 方向改写错）无法互斥

软件实现方法全部在 while () 死循环里空转（忙等），**全部【不满足】让权等待**！（其中只有 Peterson 算法满足前三条：空闲让进、忙则等待、有限等待）。

PV 操作都是记录型信号量，
# CO

Flash，小页读写，大块擦
超标量处理器采用的是**动态多发射**，**硬件动态调度**
**VLIW = 编译器静态调度**。

## CN
反码求和
ALOHA 们


IPV6，没分片，没校验和

662N4，MTU 是 1500，有效载荷长度不含基本首部 40B（而 IPV4 含的）

插 VLAN 的 Tag，插在源 MAC 地址（Source MAC）和类型字段（Type）之间。
Access 端口，Trunk 端口

