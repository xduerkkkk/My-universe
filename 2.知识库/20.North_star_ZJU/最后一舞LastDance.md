
# 英语

fluctuate between A and B；
show an overall upward trend；
rise from … to …；
personal development **ranked first at** 65%, **followed by** salary level (53%) **and** company reputation (31%), **whereas** working environment **stood at only** 9%
**strike a healthy balance between**



# 数学

解方程算出来像 x=2y 的，咋检验呢，代 y=1，x=2，代原方程看一眼！
![[_attachments/image/Pasted image 20261217142717.jpeg]]

![[_attachments/image/Pasted image 20261217143921.jpeg]]




![[_attachments/image/Pasted image 20261217144234.jpeg]]
算出这种 Q，一定在草稿纸列清楚去算矩阵乘法，不然写太小太糊了！

越写到后面，像概率论线代大题，没空间的地方，越要打草稿！
思路在草稿梳理清楚

跳步没问题，但考场上遇到下面 **2 种操作，强制降速 2 秒写清楚**，其余照常飞奔：
1. **分母里套分数 / 根号** $\to$ 强制先把底下那个翻上去再往下算；
2. **不等式两边同乘负数 / 提负号** $\to$ 强制先把正负号处理完再移项。

**算完花 1 秒看答案合不合理**！

形心看清楚算啥的，曲线，曲面，空间，对应的积分不同！

选择题，碰到似然估计什么的，（其实不止），记得写好当前写的是 L ()？ln (L)？还是求导后的结果？
也就是就算草稿纸，也要把写的是啥东西写清楚

![[_attachments/image/Pasted image 20261217113131.jpeg]]
拼秩

x 分之一积分，lnx，带绝对值！

![[_attachments/image/Pasted image 20261216113705.jpeg]]



![[_attachments/image/Pasted image 20261216113150.jpeg]]

![[_attachments/image/Pasted image 20261216112953.jpeg]]




![[_attachments/image/Pasted image 20261216112654.jpeg]]


![[_attachments/image/Pasted image 20261216103547.jpeg]]


![[_attachments/image/Pasted image 20261216112220.jpeg]]

![[_attachments/image/Pasted image 20261216101949.jpeg]]

![[_attachments/image/Pasted image 20261216094249.jpeg]]
泰勒公式可以这样，f (x) 整体替换成另一个函数整体

碰到不等式>,< 做运算时一定一定注意符号，
如果是俩个负数，不等号同时平方时需要变号!!!!

微分方程有界问题，注意定义域！看是趋于区域哪个无穷，还是说都趋于

算出点法式后的平面，第一反应，点带平面方程!


X 方< 4Y 方这种，一定记得开根号, 带绝对值!!!

Ex=xf (x) 积分，别跳步，写出来
画图了，标函数，别懒
二重积分换元了，一定记得 crdr 的 C! 

求 E (x^2)，看好了 D (x) -E (x)^2  到底带^2 没! 

![[_attachments/image/Pasted image 20261214102242.jpeg]]

![[_attachments/image/Pasted image 20261214102748.jpeg]]



![[_attachments/image/Pasted image 20261215110521.jpeg]]

![[_attachments/image/Pasted image 20261215111124.jpeg]]
![[_attachments/image/Pasted image 20261215112654.jpeg]]

S (0) 等于 1！以及积分的时候注意
![[_attachments/image/Pasted image 20261215140523.jpeg]]
![[_attachments/image/Pasted image 20261215140555.jpeg]]


![[_attachments/image/Pasted image 20261215141205.jpeg]]

![[_attachments/image/Pasted image 20261216205859.jpeg]]



# 408
问“脏块写回次数”**，别去数谁踢了谁，直接盯死**被写入的数组
注意不是读！


一旦题目里出现 `00400FC0H` 这种十六进制首地址，考场上最稳的防乱铁律只有一句话：**开局花 5 秒把所有“元素个数”全部翻译成“字节/十六进制”，然后整道题彻底忘掉 `int` 这个词！**

|                    |               |             |                 |                |                                                                                 |
| ------------------ | ------------- | ----------- | --------------- | -------------- | ------------------------------------------------------------------------------- |
| 硬件方法               | 能否用于**多处理器**？ | 能否实现**互斥**？ | 是否满足**让权等待**？   | 是否满足**有限等待**？  | 致命缺陷                                                                            |
| **1. 关中断**         | ❌ **不能**      | 单核可 / 多核不可  | —               | —              | 仅限内核单核；关中断挡不住其他 CPU 核同时访问共享区；滥用会导致系统停摆。                                         |
| **2. TSL 指令** (本题) | ✅ **能**       | ✅ **能**     | ❌ **不能**（忙等/自旋） | ❌ **不能**（可能饥饿） | 浪费 CPU 周期空转；多核时频繁写共享变量<br><br>```<br>LL<br>```<br><br>会引发严重的 **Cache 一致性总线风暴**。 |
| **3. Swap 指令**     | ✅ **能**       | ✅ **能**     | ❌ **不能**（忙等/自旋） | ❌ **不能**（可能饥饿） | 原理与性质和 TSL 完全等价，只是用局部变量 key=1 原子交换锁 L。                                          |
|                    |               |             |                 |                |                                                                                 |
|                    |               |             |                 |                |                                                                                 |
|                    |               |             |                 |                |                                                                                 |
|                    |               |             |                 |                |                                                                                 |

![[_attachments/image/Pasted image 20261216164522.jpeg]]
比大小 


![[_attachments/image/Pasted image 20261216165521.jpeg]]
注意步长问题



假设指令 $I_k$ 写寄存器 $R$（WB 固定在第 5 拍），后续指令在没有前面阻塞时，**紧邻第 1 条（$I_{k+1}$）、隔 1 条（$I_{k+2}$）、隔 2 条（$I_{k+3}$）** 读 $R$ 分别需要的**停顿拍数**：
![[_attachments/image/Pasted image 20261216170921.jpeg]]



![[_attachments/image/Pasted image 20261216160200.jpeg]]

![[_attachments/image/Pasted image 20261216161429.jpeg]]


65536,2^16 

- **提取 4 个核心数（先圈出 $m$）**
    
    - $m = \frac{\text{块大小}}{\text{元素字节数}}$（每块装几个元素，**只看前 $m$ 列**就靠它）
        
    - $S = \frac{\text{Cache总容量}}{\text{块大小} \times E}$（总组数；直接映射时 $E=1$）
        
    - $K = \frac{\text{数组列数}}{m}$（步长：一行跨几个块）
        
    - $N = \text{数组总行数}$
        
- **算踩中几个坑位 $G$**
    
    $$G = \frac{S}{\gcd(S, K)}$$
    
    _(步长 $K$ 和总组数 $S$ 决定周期，实际只会踩中这 $G$ 个组)_
    
- **分座位，跟路数 $E$ 比大小**
    
    $$N \div G = q \cdots r$$
    
    - 有 **$r$ 个组**各分到 **$(q + 1)$ 行**；其余 **$(G - r)$ 个组**各分到 **$q$ 行**。
        
    - **生死线**：组内行数 **$\le E$ 全活**（每块只缺第 1 列）；**$> E$ 全死**（按 LRU 互相踢出，每列都缺）。由此数出 $N_{\text{活}}$ 和 $N_{\text{死}}$。
        
- **只截取前 $m$ 列算缺失率 / 命中率**
    
    $$\text{缺失率} = \frac{N_{\text{死}} \times m + N_{\text{活}} \times 1}{N \times m}, \qquad \text{命中率} = 1 - \text{缺失率}$$

**题目】**

某按字节编址的计算机，数据 Cache 容量 **$2\text{KB}$**，块大小 **$32\text{B}$**，采用 **2 路组相联**（LRU 替换），初始为空。二维数组 `int A[20][32]`（`int` 占 $4\text{B}$）按行优先连续存放，首地址对齐 Cache 第 0 组，执行**列优先**遍历，求**缺失率**与**命中率**。

**【考场草稿纸 4 行标准写法】**

1. **定参数**：每块装 $m = 32/4 = \mathbf{8}$ 个 `int`；路数 $E = \mathbf{2}$；总组数 $S = \frac{2048}{32 \times 2} = \mathbf{32}$ 组；每行步长 $K = 32/8 = \mathbf{4}$ 块；总行数 $N = \mathbf{20}$。
    
2. **算坑位**：$G = \frac{32}{\gcd(32, 4)} = \mathbf{8}$ 个组（每次跨 4 组，踩中 `0, 4, 8, ..., 28` 共 8 个组）。
    
3. **分座位比 $E$**：$20 \div 8 = 2 \cdots 4$
    
    - 前 **4 个组**各挤进 $2 + 1 = \mathbf{3}$ 行（$3 > E=2$，容量不够全冲突 $\implies N_{\text{死}} = 4 \times 3 = \mathbf{12}$ 行）。
        
    - 后 **4 个组**各坐进 $\mathbf{2}$ 行（$2 \le E=2$，刚好装下无冲突 $\implies N_{\text{活}} = 4 \times 2 = \mathbf{8}$ 行）。
        
4. **看前 $m=8$ 列算结果**：
    
    $$\text{缺失率} = \frac{12 \times 8 + 8 \times 1}{20 \times 8} = \frac{104}{160} = \mathbf{65\%}, \qquad \text{命中率} = 1 - 65\% = \mathbf{35\%}$$


改进版 clock
- **第一轮**：找第一个 `(0, 0)`，**不修改**任何标志位。

- **第二轮**：若没找到，重新扫描找第一个 `(0, 1)`，同时**将扫描过的帧的访问位设为 `0`**。

- **第三轮**：若还没找到，重新扫描找第一个 `(0, 0)`，**不修改**标志位。

- **第四轮**：若还没找到，重新扫描找第一个 `(0, 1)`，**不修改**标志位。



量纲分析法检错
![[_attachments/image/Pasted image 20261216143952.jpeg]]



Cache 题，如果给的是字节地址，那么除以块大小，算的是多少主存块！除余是块内字节地址
如果给的主存块号，直接除以当前行数/组数！
**商就是 Tag，余数就是组号**

采用四体低位交叉存储模式，工作时每 1/4 个存储周期启动一个体。若每个体的存储周期为 50ns
那是说稳定后，四分之一存储周期就吐一个存储单位!


要求啥，先把要求的名词写在答题卡上，加冒号，
格式写清楚，然后直接填好了。不要按反帽子

PV 大题看好，  P (empty); V (full)，这种一套互锁，你

看好了，RTT，是一来一回。

发送首序号是 1，发了 n 个字节，末字节序号是 n-1+1=n

![[_attachments/image/Pasted image 20261212151417.jpeg]]


前转中，从后往右扫，操作符入栈，
先弹出来的放前面
后转中，从左往右扫，操作符入栈，先弹出来的放后面，

在常规的升序多路归并（每次选最小元素）里，败者树的非叶结点记录的败者段号是==**比较中关键字较大的那个**==

并查集**不是**“把每个边归到顶点”，而是**每个顶点是一个元素**，并查集维护的是**顶点的连通分量**。每加一条边

```
(u,v)(u,v)
```

，是把

```
uu
```

所在的顶点集合与

```
vv
```

所在的顶点集合合并。





平衡二叉树调整，即叔叔黑调整。
![[_attachments/image/Pasted image 20261213191701.jpeg]]

https://www.bilibili.com/video/BV1fw41117zt/?spm_id_from=333.337.search-card.all.click
![[_attachments/image/Pasted image 20261216162946.jpeg]]



谁最重要谁最后排（类比基数排序），一般除了第一个可以不稳后面的都必须稳

int 和 unsigned 放一起比大小，**有符号自动变成无符号**。

**设备无关层查的是：【用户权限 & 设备保护】**
**设备驱动层查的是：【硬件参数合法性 & 设备状态】**

