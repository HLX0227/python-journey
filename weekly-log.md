# 每周复盘

> 规则：每周日晚 15 分钟。写了才算数，哪怕只有三行。
> 这份 log 是懈怠时的证据链，也是以后简历和面试的素材库。

---

## 第 1 周

**做了什么**
- 搭好环境：PyCharm + Python 3.12 + Git，GitHub 仓库建立并打通推送
- Python 基础：变量、数据类型、f-string、字符串方法（strip/split/upper）
- input() 接收输入 + int() 类型转换，写了一个个人信息卡片程序
- 列表：索引、负索引、切片、append/remove/del、for 遍历、enumerate、反转
- 学会看报错：TypeError / NameError / ValueError
- 学会调试：用 type() 和 repr() 定位问题，而不是靠猜

**卡在哪**
- input() 返回字符串，`"19" + 1` 报 TypeError → 用 int() 解决
- 误用 string() 转字符串 → Python 里是 str()，没有 string() 这个函数
- remove('王芳') 报 ValueError → 排查发现列表里套了列表（元素是 ['王芳'] 不是 '王芳'），用 type() 定位后修正
- git push 报 502 → 代理问题，重试后恢复

**下周做什么**
- 字典（dict）基础，把 card.py 改造成字典版本
- while 循环 + break
- 函数定义与调用
- LeetCode 简单题每天 1 道

---

## 第 2 周

**做了什么**
- 字典、字典套列表、平均分/找最大/查找三个经典算法、
         学会 break、标志位、None

**卡在哪**
- >= 和 > 的并列行为、else continue 空转（已解决）

**下周做什么**
- 函数——把今天这些代码全部重构成函数

---

## 第 3 周

**做了什么**
- 函数定义与重构、把 roster 拆成 4 个函数

**卡在哪**
- return 类型错、忘写 return、静默 f-string bug
         ——全部用 repr/诊断代码定位解决

**下周做什么**
- 函数进阶（默认参数、多返回值）+ 文件读写

---

## 第 4 周

**做了什么**
- 默认参数、可变默认值陷阱(None哨兵)、json文件读写、
         给 roster 加上持久化（加载→操作→存盘）

**卡在哪**
- 忘 return 重演、def 位置、浮点长尾（已解决）

**下周做什么**
- 异常处理 try/except、把 add_student 做成完整 CRUD

---

## 第 5 周

**做了什么**
- 函数与重构、默认参数、可变默认值陷阱(None哨兵)、
         json持久化、try/except、完整CRUD、种子数据、重启验证法
**卡在哪**
- return类型错、忘return、边遍历边删、kept=i贴标签
         ——全部定位并修复

**下周做什么**
- argparse + TODO 工具

---

## 第 6 周

**做了什么**
- argparse：位置参数 vs 可选参数、default、type=int 自动校验、--help 自动生成
- 读懂 usage 行：方括号=可选，无方括号=必填
- 子命令 subparsers：add/list/del/done 命令路由（if/elif args.command）
- 完成 TODO 工具 todo_app.py：字典列表存任务、json 持久化、异常处理、边界检查
- 补写了 week06/README.md（功能、用法、技术要点、踩坑日志）
- 验收：done 99 不崩溃、重启后勾选状态还在（持久化验证通过）

**卡在哪**
- 命令少了 python 前缀 → pythonw 无控制台，"无事发生"之谜
- `python python ...` 打重了 → 读报错发现把 python 当成了文件名
- 注册了 del 但没写 elif 分支 → "两层不一致"：--help 里有它、跑起来掉进 else
- 差一错误：id < len(tasks) 应为 <=，导致最后一项无法操作
- del 是 Python 关键字不能当变量名，但可以作为字符串命令名

**下周做什么**
- 给 todo_app 写 pytest 单元测试（阶段 1 最后一块拼图）
- 开始阶段 2：SQL 基础 + LeetCode 数据库题
- 补 LeetCode：数组/字符串简单题每天 1 道（这两周欠账了 😄）

## 第 7 周

**做了什么**
- 安装 pytest（第一次用 pip 装第三方库），给 TODO 工具写了 4 个单元测试
- 学会 assert 断言：测试"不崩溃"和"不改坏数据"两种检查
- 理解 import 机制：import 会把整个文件执行一遍
- 给 todo_app.py 加上 `if __name__ == '__main__':` 门禁，
  让代码"直接运行"和"被 import"两种用法互不干扰
- 搞懂 pytest 两个规则：只收集 test_ 开头的函数；
  测试文件要和被测代码同目录（import 搜索范围）
- 阶段 1 结业：命令行 TODO 工具 + 测试 + README ✅

**卡在哪**
- ModuleNotFoundError：测试放 week07、代码在 week06，隔壁楼看不见
  → 把测试移到代码旁边解决
- SystemExit: 2：import todo_app 时主流程的 parse_args() 被连带执行
  → 加 __name__ 门禁解决
- no tests ran：函数名写成 tasks_add，pytest 不认
  → 改名 test_add（只收集 test_ 开头的）
- 路径打错：命令里写 week07 实际在 week06 → not found 就是字面意思

**下周做什么**
- 阶段 2 开始：SQL 基础（SELECT/WHERE/JION/GROUP BY）
- LeetCode 数据库题库，每天 1-2 题
- 补上欠的算法题（数组/字符串简单题）
- 了解：把 todo.json 的数据搬进 SQLite 数据库（SQL 第一课的实战）

---

## 第 8 周

**做了什么**
- 第一次盲写测试（top_by 通用找最大）：算法主干全对，
  暴露出 or 短路顺序和初始值语义两个缺口
- SQL 第一课（sqlite3，零安装真数据库）：
  CREATE TABLE IF NOT EXISTS / INSERT + ? 占位符 / commit / SELECT / UPDATE
- 观察并理解了三个数据库特性：
  ① 数据跨运行持久存在（第二次跑变 4 行，INSERT 不幂等）
  ② AUTOINCREMENT 编号只涨不回头（id 从 3 继续）
  ③ UPDATE 的效果永久改变后续查询（"1 不见了"= 被 WHERE done=0 过滤，
     数据没丢，状态变了）
- 建立 SQL 记忆策略：背 20% 思维（CRUD 四动作、? 防注入、commit 纪律），
  查 80% 语法（拼写忘了就查文档，查得快也是职业技能）

**卡在哪**
- IF NOT EXIST 少个 S → 学会读 SQL 报错：near "XXX" = 读到这个词就懵了
- 文件夹建错位置（week08 建在根目录不在 practice 里）→ No such file 时
  信 traceback/dir 的磁盘真相，不信记忆；相对路径认"站在哪运行"不认"文件在哪"
- 项目里出现两个 mydb.db → 工作目录决定数据库落在哪，删掉多余的
- "查询没区别" → 因为 6 行数据 done 全是 0，没有可过滤的差异；
  先怀疑数据没差异，再怀疑代码有 bug
- UPDATE 语句混搭：写死了 id=2 却还挂着参数 (1,) → 口诀：几个 ? 给几个值

**下周做什么**
- SQL 第二课：DELETE + 多表 JOIN 初步
- 实战：把 todo_app 的 json 存储改造成 SQLite 存储（阶段 2 里程碑）
- LeetCode 数据库题开刷（简单 10 题）
- 盲写题：add_task(text)（sqlite3 插入函数）

---

## 第 9 周

**做了什么**
- 第二次盲写：add_task(text) 结构全对，lastrowid 拿到新行 id
- 给数据库函数写 pytest：确立"先执行→再查询→后断言"三段式，
  用 uuid 唯一标记解决测试幂等，用指定列名解决 SELECT * 错位
- SQL 第二课：DELETE + rowcount、lastrowid、UPDATE 改名实验
- JOIN 多表查询跑通：users + orders 两表，ON user_id = id 缝合
- 亲手验证数据库设计第一原理：名字只存一份、其他地方存 id 引用、
  JOIN 现场关联 → UPDATE 一处改名，所有订单显示自动跟着变
- 建立 mistakes.md 踩坑本（环境/语法/调试/测试/SQL 五类归档）

**卡在哪**
- 参数收了却没用：add_task 里 INSERT 写死 ('任务1',) → 测试查库当场抓获
  "静默说谎"bug；口诀：几个 ? 给几个值
- 测试第二次跑 rows=2 → 往共享状态写的测试不幂等 → uuid 唯一标记
- SELECT * 让断言下标错位（拿到 id 不是 text）→ 测试要指定列名
- CREATE TABLE 列间漏逗号 → SQLite 不报语法错，把 price 吞进类型 →
  照妖镜 PRAGMA table_info；改表结构必须删库重建（IF NOT EXISTS 不更新旧表）
- 删了 shop.db 还报旧结构 → 相对路径认"站在哪运行"不认脚本位置，
  真库在项目根 → 用 __file__ 锚定路径，永久解决
- JOIN 输出是 id 不是名字 → 自己 SELECT 挑错了列；ON 负责缝，SELECT 负责挑

**下周做什么**
- 大项目：todo_app 从 json 换成 SQLite 存储（函数签名不变，命令行体验不变，
  换发动机 = 第一次"重构不改行为"实战）
- 迁移时同步改造 pytest（查库断言版）
- LeetCode 数据库简单题开刷（本周欠账 😄）
- 盲写题预告：del_task(task_id)，用 rowcount 返回删除行数

---

## 第 10 周（日期：2026-10-27）

**做了什么**
- 第三次盲写：del_task(task_id) 一次写通核心（DELETE+commit+close+rowcount）
- 大项目完成：TODO 工具 2.0——存储引擎从 JSON 迁移到 SQLite，
  命令行体验保持不变（argparse 子命令、if/elif 路由一行没改）
- 数据层重写：init_db 建表 / load_tasks 用 sqlite3.Row 按列名取值 /
  cmd_add·done·del 改为即时 INSERT·UPDATE·DELETE+commit
- 用 rowcount 做诚实报告：操作 0 行时告知"没有该任务"，替代手动 len 边界检查
- cmd_list 显示真实 id：界面编号=数据库主键，杜绝删行后改错目标
- 实验验证 AUTOINCREMENT：删掉 id=2 后新任务领到 id=3，编号出现"空洞"
  ——空洞恰恰证明身份系统在工作
- 更新 week10/README.md（1.0 vs 2.0 对比表、技术要点、迁移踩坑清单）

**卡在哪**
- connect() 漏传 DB → 盲写时写熟了，迁移时反而漏（肌肉记忆也会偷懒）
- 主流程 tasks 未定义 → 换发动机时忘了取消 load_tasks() 的注释
- SELECT FROM 漏列清单 → near "FROM": syntax error，用读 SQL 报错法秒定位
- schema 漂移二犯：代码加了 AUTOINCREMENT 但 id 仍被复用 →
  旧表是早期版本建的，IF NOT EXISTS 跳过重建 → 删库重建；
  新武器：SELECT sql FROM sqlite_master 查表真实建表语句
- 修正旧认知：INTEGER PRIMARY KEY 不带 AUTOINCREMENT 会复用最大 id
- 事务边界首体验：del 时 NameError 崩在 commit 之后 → 删除已生效，
  "程序崩了"≠"什么都没发生"
- f-string 漏 f：print('没有id为{id}的任务') 原样吐花括号

**下周做什么**
- 给 todo_db 写迁移版 pytest（查库断言 + 测试专用内存库 :memory:）
- 把旧 todo.json 的数据搬进 todo.db（数据迁移实战）
- LeetCode 数据库简单题开刷（连续两周欠账了 😄😄）
- 阶段 2 后半程：pandas 数据处理入门

---

## 第 11 周（日期：2026-10-28 ~ 11-03，含三天忙人模式）

**做了什么**
- 依赖注入改造：todo_db 四个命令函数全部改收 conn，主流程发通行证；
  cmd_list 不碰库所以不收——该注入的注入，不该注入的不硬塞
- 测试迁移：fresh_db() 用 :memory: 内存库，测试天然幂等、不碰真库；
  3 passed（test_add / test_done / test_done_wrong_id）
- count_by(conn, done_value) 上线：list 末尾新增"未完结 X · 已完成 Y"汇总，
  练习题变产品功能
- summary(conn)：函数调用函数，返回 total/done/todo 字典；
  讨论 total 两种算法（COUNT(*) vs done+todo）的隐藏假设并写注释
- longest_task(conn)：SQL 排序挑选（ORDER BY LENGTH DESC LIMIT 1），
  学会"一件事一台机器干"，去掉冗余的 Python 冠军循环
- 数据搬家 migrate.py：todo.json → todo.db，带完成状态迁移，
  集合判重 + 连跑两遍验证幂等（第二遍新增 0 条）
- pandas 第一课：read_sql 读库、布尔筛选、value_counts、str.len 向量化、
  sort_values；三个一行挑战全过；交叉验证（pandas 与 SQL 统计结果一致）

**卡在哪**
- import todo_db 崩 NameError(conn) → 门禁留缝：conn.close() 在 if 块外；
  凡依赖运行时变量的代码必须缩进进门禁
- Incorrect number of bindings → 几个 ? 给几个值，单元素元组带逗号
- 测"不误伤"先造"在场者"：空表测不出边界行为；rows[98] 是第98行不是 id98
- unable to open database file → dirname 少数一层，practice 叠了两层；
  路径报错第一动作 print(路径)
- Cannot operate on a closed database → conn.close() 跑在后续使用之前，
  关门顺序也是设计
- tuple indices must be integers（两次）→ 默认行是元组只认数字下标；
  其中一次是导师模板里的雷：没设 conn.row_factory = sqlite3.Row 就写 row['text']
  → 教训：谁写的代码都敢怀疑，抄来的模板逐行问"为什么能跑"
- SELECT FORM → FROM 打反；traceback 穿过 pandas 时先看"它手里拿的是什么"，
  第三方库往往只是信使
- pandas 筛选后行号不连续 → index 是标签不是位置：过滤杀死位置，杀不死身份
  （列表下标/数据库id/pandas标签，三个世界同一条规律）

**下周做什么**
- 阶段 2 毕业项目：用 pandas 分析一份真实数据集
  （读取 → 清洗 → 三个业务问题 → 结论报告）
- done_rate(conn)：完成率 + 除零保护（空表 total=0 时除法会怎样）
- LeetCode 数据库简单题开刷（连续三周欠账了 😄😄）
- 忙人模式备忘：每周 1 次 × 1 小时也可，回来的次数才作数

---

## 第 12 周（日期：2026-11-04）

**做了什么**
- done_rate(conn)：完成率 + 除零保护；用 :memory: 空库验证返回 0 不崩
- 阶段 2 毕业项目：解析自己仓库的真实 git 历史（31 次提交 / 1552 行新增）
  → DataFrame → 三个业务问题（星期分布 / Top3 高产日 / 深夜提交数）
- 产出 week12/REPORT.md：三条发现 + 方法自检节（主动交代数据局限）
- 交叉对账：Top3 高产日与 weekly-log 最长三篇互证通过
- 解析器三问自测全过：split('|',3) 保险丝 / 缺统计行=默认值 0 / _ 丢弃手势

**卡在哪**
- done_rate() takes 0 positional arguments but 1 was given → 定义漏 conn 参数；
  更深：函数体偷偷用全局 conn = 隐藏依赖，测试喂不进数据 → 参数写进签名
- 正则那行看不懂 → 果断换成 split+关键词六行版：能解释的代码才属于自己
- "代码跑通了但什么都看不懂" → 停下逐行弄懂 + 三问自测，
  跑通后停下来弄懂才是工程师和粘贴员的分界线

**下周做什么**
- 阶段 3 开门：Flask 第一课（路由 / JSON / 状态码）
- search_tasks(conn, keyword)：LIKE + % 包参数
- LeetCode 数据库题欠账第四周 😄😄😄

---

## 第 13 周（日期：2026-11-07 ~ 11-08）

**做了什么**
- Flask 第一课：server.py 三扇门（/ 、/tasks 、/tasks/<int:id>），
  浏览器亲眼看到程序"站着等敲门"，终端日志每请求一行
- 状态码语言上手：200 看成功 / 201 生成功 / 400 递的没法用 /
  404 查无此门 / 405 门不接这种敲法
- /search 门：query 参数 request.args.get + LIKE '%kw%' 模糊搜索；
  空搜索=全列表（%% 匹配一切）作为设计决定写进注释
- POST /tasks：methods=['GET','POST'] 同门两种敲法；
  get_json(silent=True) + strip 安检 + lastrowid 回传 + 201
- client_test.py：requests 客户端五连验证（201/400/400/200/列表+1），
  API 的 server 与 client 两端都是自己写的
- jsonify 中文：app.json.ensure_ascii = False（json.dump 同款开关）

**卡在哪**
- import todo_db 找不到 → sys.path.append 亲手改搜索清单；
  并认清两张清单：Python 运行时的 sys.path vs PyCharm 静态检查的清单
  （IDE 标红 ≠ 运行报错，终端才是法官）
- sqlite3.connect('todo_db.DB') 带引号 = 打开名叫这串字符的文件（空库雷）
  → 不带引号才是取变量
- home 门牌被写成 /tasks → 根地址 404 + 门牌冲突（先登记的赢）
- {'error', '...'} 逗号写成集合 → jsonify 崩 TypeError；花括号内逗号=集合、冒号=字典
- search 的 get('') 参数名写空 → None 拼字符串崩；fetchone 用在搜索门（下一颗雷，提前排掉）
- ConnectionRefusedError → 服务器没在跑；学会双终端模型（一个站岗一个敲门）
  与排查顺序：活着吗 → 门对吗 → 函数对吗
- r.json() 对纯文本响应崩 JSONDecodeError → .json() 是断言不是转换，文本门用 .text
- 客户端不幂等：每跑一次 client_test 插一条"POST 测试"（id 8/9/10 三条躺库）
  → 下次用 DELETE 门清场

**下周做什么**
- PUT /tasks/<id> 与 DELETE /tasks/<id>：CRUD 全网齐，
  顺手用 DELETE 清掉三条 POST 测试
- 安全三件套意识：验证（已会）/ 认证（待学）/ 关 debug（已知为什么）
- LeetCode 数据库题欠账第五周 😄😄😄😄

---

## 第 14 周（日期：2026-11-11）

**做了什么**
- DELETE /tasks/<int:id> 上线：rowcount 报告删除行数，0 行返回 404
- PUT /tasks/<int:id> 上线：整体替换 text，安检 400 在查户口 404 之前
- client_test 扩展到九连：201/400/400/200/200 + PUT 200/404/400 +
  DELETE 200/404，全部按预期返回
- 状态码阶梯四格全踩：ConnectionRefused → 405 → 500 → 200/404
- 四敲法语义表建立：GET 看 / POST 生 / PUT 整体替换 / DELETE 删
- DELETE 幂等之辩：实现选"第二次返回 404"派，并在注释写明理由

**卡在哪**
- conn.rowcount 报 AttributeError：rowcount 住在 cursor 上，
  conn.execute() 的返回值才是 cursor → cur = conn.execute(...)
- 改了路由但 DELETE 返回 405：运行中的服务器 ≠ 屏幕上的代码
  → 编辑器星号=没保存；Address already in use=旧进程占端口；
  四拍子：保存→停旧→起新→看 Running on
- 405 的响应体是 HTML，r.json() 照旧 JSONDecodeError
  → 状态码先于响应体看：print(r.status_code, r.text)
- 重复 DELETE 同 id 返回 404 被当成故障：
  那是诚实报告在正常工作，先分清哪条输出是好消息
- 清场 id 写死 (9,10)，实际 POST 测试已经涨到 id=17
  → 按内容点名（过滤 text == 'POST 测试'）而不是按记忆下标

**下周做什么**
- 按内容批量清场，回到 5 条原始任务基线
- PATCH /tasks/<id>/done：翻转完成状态
- 周报补记第 14、15 周

---

## 第 15 周（日期：2026-11-16）

**做了什么**
- 按内容清场：待清 id 列表由 GET 结果过滤文本生成，删到剩余 5 条基线
- PUT 还原被改名的 3 号任务（c改名了 → c）
- PATCH /tasks/<int:id>/done 上线：done = 1 - done 一行完成翻转
- 翻转闭环验证：200 done:0 → 200 done:1（回原状）→ 404 查无此任务
- 顺手补上 row.close()，保持"开了就关"的习惯
- API 设计辨析：翻转（PATCH toggle，不幂等）vs 赋值（PUT + {"done": true}，幂等）

**卡在哪**
- 清场时硬编码 id 再次失效（id 已涨到 21）
  → 内容点名才是可靠定位，位置和记忆都不可靠
- PATCH 路由要先保存+重启才生效，四拍子第二次用顺了
- 翻转语义天然不幂等，是设计选择不是 bug；要知道自己选的是哪种

**下周做什么**
- 给 API 穿人衣服：Flask 模板渲染 HTML 页面，
  让不用代码的人也能点按钮用 TODO（阶段 3 第二课）
- 安全三件套：认证（最简单的 token 方案）/ 关闭 debug / 限流意识
- LeetCode 数据库题欠账第六周 😄😄😄😄😄

---

## 第 16 周（日期：2026-11-20）

**做了什么**
- 先手写 `/plain` 路由体会痛点：字符串拼 HTML，越加功能越乱
- 建 `templates/index.html`：`{% for %}` 循环 + `{% if %}` 判断 + `{{ }}` 输出，
  `/` 改成 `render_template('index.html', tasks=rows)`，页面正常显示 5 条任务
- `/add` 表单：`request.form.get('text')` 读表单（不是 get_json），
  INSERT 后 `redirect(url_for('home'))` —— Post/Redirect/Get 模式
- 实测 XSS 转义：加一条 `<b>粗体</b><script>alert(1)</script>`，
  页面原样显示尖括号文字，不粗也不弹窗 → Jinja 自动转义在岗
- PRG 验证：提交后按 F5 不重复插入

**卡在哪**
- 访问 `/` 返回 405 Method Not Allowed → `/` 被改成了 POST-only，
  浏览器发的是 GET；修正：`/` 留 GET 给 home，`/add` 收 POST 给表单
- 把清理脚本 `requests.delete(...)` 粘进了 server.py 第 122 行 →
  服务器启动时自己敲自己（5000 端口还没起）→ ConnectionRefused，
  且 app.run() 永远执行不到；服务端与客户端必须分文件分终端
- 表单提交是 `application/x-www-form-urlencoded`，不是 JSON →
  `request.get_json()` 拿到 None，必须用 `request.form.get()`
- SQL 字符串下的红波浪线是 PyCharm 的 SQL 方言检查噪音，不是错误
- 编辑器星号 = 没保存 = debug 重启没发生（四拍子第三次生效）

**下周做什么**
- 给页面装操作按钮：纯 HTML 表单（勾选/删除，简单但刷新）或
  一小段 JS fetch 调 JSON API（不刷新，现代做法）
- 前后端打通那一刻：前端到后端的完整闭环
- LeetCode 数据库题欠账第七周 😄😄😄😄😄😄

---

## 第 17 周（日期：2026-11-22）

**做了什么**
- `POST /toggle/<id>` 与 `POST /delete/<id>` 两个路由：翻转/删除后 redirect 回首页
- index.html 每个任务挂两个小表单（完成/删除），按钮文案随状态切换
- 踩坑修复：一次点击触发 PATCH + POST 两个请求 → 两次翻转互相抵消，页面"没反应"
- 分清前端两种做法：表单版（type="submit"，刷新）vs JS 版（type="button" + fetch，不刷新）
- 认知：HTML 表单只支持 GET/POST，所以页面按钮走 POST+路径，API 才有 PATCH/DELETE

**卡在哪**
- 点击"完成"页面无变化 → `<button>` 在 form 里默认 `type="submit"`，
  onclick 的 fetch 与表单提交同时发生 → 一动作两请求，翻两次等于没翻；
  日志每次点击两行就是铁证
- 前端代码看不懂 → 明确"手写第一版、之后复制改"，不必背 HTML/CSS

**下周做什么**
- 安全三件套：token 认证 / 关闭 debug / 密钥外置
- 给 API 加认证头，实测 401

---

## 第 18 周（日期：2026-11-28）

**做了什么**
- `require_token` 装饰器：`@wraps(f)` + `wrapper(*args, **kwargs)`，
  校验 `request.headers.get('X-Token')`，不匹配返回 401
- 装饰器正确位置：`@app.route` 在上、`@require_token` 在下
- 口令外置：`TOKEN = os.environ.get('APP_TOKEN', 'dev')`，改口令不改代码
- 只给 `/tasks` 挂门禁，`/` 页面路由不挂 → 验证"API 用 token、网页用 cookie/session"分工
- 实测：浏览器访问 /tasks 得到 `{"error":"未认证"}` 401；页面 / 正常打开
- client_test 全部请求加 `headers={'X-token': 'dev'}`，401/200/201 各就各位

**卡在哪**
- 加了装饰器但 /tasks 仍返回 200 → 没保存/没重启（四拍子），
  日志 200 说明门禁根本没执行
- client_test 报 `TypeError: string indices must be integers`
  → 401 的响应是 `{"error": ...}` 字典，迭代字典得到键字符串；
  认证开启后所有客户端请求都要带卡
- 环境变量默认 'dev' 与测试里的 'dev-token-123' 不一致 → 口令要对齐

**下周做什么**
- 阶段 3 毕业考：完整 README + 部署方案（局域网/学生服务器）
- 给页面加查看单条的详情页（复习 <int:> 路由 + 模板）
- LeetCode 数据库题欠账第八周 😄😄😄😄😄😄😄

---

## 第 19 周（日期：2026-12-02）

**做了什么**
- `/health` 健康检查接口（不挂门禁——监控系统来敲门时没带卡）
- 部署参数：`app.run(host='0.0.0.0', port=5000, debug=False)`
  —— 从"只有本机能开"到"局域网可访问"
- 写 `practice/week13/README.md`：功能、技术栈、运行方式、12 个接口表、
  状态码约定、调用示例、目录结构、**已知限制**（页面无认证/共享密钥/无 HTTPS/无 CSRF）
- 阶段 3 正式归档

**卡在哪**
- 校园网无法演示局域网访问：`ipconfig` 显示 10.246.x.x 大内网 +
  AP 隔离，同 Wi-Fi 设备互相不可见 → 网络拓扑问题，不是代码问题；
  改在家用路由器或手机热点下演示
- GitHub 推送两次 `Connection was reset` → 校园网对 github.com 的 HTTPS
  连接被重置；本地 commit 已保住，换时段/配代理/改 SSH 都能解决
- 安全现状认清：API 有 token 门禁，页面路由完全裸奔，
  **不能挂公网**（否则删除按钮发给整个网段）

**下周做什么**
- 进阶段 4：AI 应用层（LLM API 调用 / Prompt / RAG 入门）
- 给页面补认证（cookie/session），让公网部署具备前提
- LeetCode 数据库题欠账第九周 😄😄😄😄😄😄😄😄

---

## 第 20 周（日期：2026-12-07）

**做了什么**
- 阶段 4 开场：`week20/llm_first.py` 打通第一次 LLM 调用
- 请求结构：`requests.post(BASE_URL, headers={'Authorization': f'Bearer {key}'},
  json={'model': MODEL, 'messages': [{'role': 'user', 'content': text}]})`
- 响应解析：`resp.json()['choices'][0]['message']['content']`
- 密钥外置：`API_KEY = os.environ.get('LLM_API_KEY')`，
  不在代码/截图/Git 里出现 key
- 错误分型：401=卡问题、429=服务繁忙、超时=网络
- 指数退避重试：1s → 2s → 4s，三次用尽优雅放弃
- 换模型解决繁忙：GLM-4.7-Flash 持续 1305 → GLM-4.5-Air 成功出结果
- 认知：国内平台多为 "OpenAI 兼容"，换厂商只改 BASE_URL + MODEL

**卡在哪**
- 把 LLM 客户端函数写进 server.py（路由文件）→ 职责混乱、
  引用的 MODEL/API_KEY 未定义；应独立成 llm_first.py
- 判断条件写反：`if resp.status_code == 200` 却打印"失败"
  → 应为 `!= 200`
- 终端里 `$env:LLM_API_KEY` 设置后点绿色运行按钮仍 401
  → 运行按钮是新进程，不继承终端会话变量；在同一终端跑 python 才行
- `wait` 未定义报 NameError → 429 分支里少抄了 `wait = 2 ** i`；
  简化方案：直接内联 `time.sleep(2 ** i)`
- 429 持续重试三次仍失败 → 模型负载问题，换模型或换时段

**下周做什么**
- Prompt 工程第一课：让模型输出固定 JSON，再解析
- 把 LLM 接进 TODO：自然语言 → 结构化任务 {"text": ..., "due": ...}
- LeetCode 数据库题欠账第十周 😄😄😄😄😄😄😄😄😄

---

## 第 21 周（日期：2026-12-08）

**做了什么**
- `week20/llm_task.py` 打通"自然语言 → 结构化任务 → 入库"流水线
  实测：`明天下午三点提醒我交作业` → `{'id': 27, 'text': '提醒我交作业', 'due': '2026-12-09 15:00'}`
- 系统提示词定 JSON 契约，并把 `date.today()` 注入提示词
  （模型不知道今天几号，相对时间必须靠这个）
- `temperature=0.1` 降低随机性
- `extract_json` 宽进：去 markdown 围栏、抓首尾大括号、json 解析失败返回 None
- `validate_task` 严出：必填 text、due 归一为字符串或 None
- `ensure_due_column`：`PRAGMA table_info` 检查 + `ALTER TABLE ADD COLUMN due TEXT`
  —— 不删库的表结构迁移
- 职责拆分：`llm_first.py` 只负责发请求，`llm_task.py` 负责任务业务
- 迭代 Prompt：发现 text 把"提醒我"也带上了，加一条"去掉提醒我/记得/帮我等前缀"

**卡在哪**
- tool 与业务混用：llm_first 里塞了 sqlite/ensure_due_column → 拆成两层
- `NameError: call_llm_with_system` → 上一步只替换了 llm_first，llm_task 少了定义
- `sys.path.append` 写在 import todo_db 之后 → 顺序错，模块找不到
- `call_llm_messages` 里沿用旧参数名 `user_text` → 新函数收的是 messages
- 提示词里 JSON 大括号与 `str.format` 冲突 → 改用 `replace('{today}', ...)`
- 运行按钮读不到终端里的 `$env:` 变量（第二次踩）→ 同一终端跑 or setx

**下周做什么**
- 把 nl_to_task 接到网页：一句话输入框 → 自动生成任务
- 开始 RAG 入门：让模型基于自己的文档回答
- LeetCode 数据库题欠账第十一周 😄😄😄😄😄😄😄😄😄😄

---

## 第 22 周（日期：2026-12-14）

**做了什么**
- 网页接入 LLM：`index.html` 加"用一句话添加"表单，`action=/nl`
- `server.py` 加 `POST /nl` 路由：读表单 → 调 `nl_to_task(text)` → redirect（PRG）
- 跨目录导入：`sys.path.append(week20)` 必须在 `from llm_task import ...` 之前
- 启动时调用 `ensure_due_column()`，保证 due 列存在
- 任务列表显示 due（`{% if t['due'] %}`）
- 端到端闭环打通：浏览器表单 → Flask → LLM → JSON 校验 → SQLite → 302 → 页面
- 验收：输入"明天下午三点交作业" → 库里出现带 due 的任务，页面显示 ⏰

**卡在哪**
- 地址栏访问 `/nl` 返回 405 → 该路由只接 POST，浏览器导航是 GET；
  表单入口在首页，不该直接开 URL
- `nl_to_task(conn, text)` / `ensure_due_column(conn)` 参数传错
  → 两个函数都是无连接参数、内部自建连接；路由不该帮忙开库
- server 进程读不到 `LLM_API_KEY`（第三次踩）→ 必须在设了变量的终端启动，
  或 setx 后重启 IDE；**API_KEY 在 import 时快照，改完必须重启进程**
- 建议启动时 print 自检 `bool(os.environ.get('LLM_API_KEY'))`

**下周做什么**
- RAG 入门：文档切块 → embedding → 向量检索 → 让模型基于资料回答
- 用 week13/README.md 当第一份语料，做"能回答项目问题"的小助手
- LeetCode 数据库题欠账第十二周 😄😄😄😄😄😄😄😄😄😄😄