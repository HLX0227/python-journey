# TODO 待办工具（Flask 全栈版）

一个从命令行一路长起来的 TODO 应用：**JSON API + 网页界面 + token 认证**，数据存在 SQLite。
前身是 `week06`（json 存储）和 `week10`（SQLite 存储）的命令行版本。

## 功能

**网页界面**
- 查看任务列表（带完成状态）
- 表单添加任务
- 一键完成 / 取消完成
- 一键删除

**JSON API**
- 任务增删改查、完成状态翻转、关键词搜索
- `X-Token` 请求头认证（当前仅 `/tasks` 的 GET / POST 启用）

## 技术栈

| 层 | 技术 |
|---|---|
| Web 框架 | Flask |
| 数据库 | SQLite（标准库 sqlite3） |
| 模板 | Jinja2（`templates/index.html`） |
| 测试客户端 | requests |

## 运行

```bash
pip install flask requests
python practice/week13/server.py
```

- 默认地址：`http://127.0.0.1:5000`
- 局域网访问：`app.run(host='0.0.0.0', port=5000, debug=False)`，再用 `ipconfig` 查本机 IPv4，手机访问 `http://<IP>:5000`
- API 口令：环境变量 `APP_TOKEN`，未设置时默认 `dev`

```powershell
$env:APP_TOKEN='dev-token-123'
python practice/week13/server.py
```

## 接口一览

| 方法 | 路径 | 说明 | 认证 |
|---|---|---|---|
| GET | `/` | 任务列表页面 | 否 |
| POST | `/add` | 表单添加（form 编码） | 否 |
| POST | `/toggle/<id>` | 表单翻转完成状态 | 否 |
| POST | `/delete/<id>` | 表单删除 | 否 |
| GET | `/tasks` | 任务列表（JSON） | **是** |
| POST | `/tasks` | 新建任务（JSON） | **是** |
| GET | `/tasks/<id>` | 单条任务 | 否 |
| PUT | `/tasks/<id>` | 修改文本 | 否 |
| DELETE | `/tasks/<id>` | 删除任务 | 否 |
| PATCH | `/tasks/<id>/done` | 翻转完成状态 | 否 |
| GET | `/search?keyword=` | 关键词搜索（LIKE） | 否 |
| GET | `/health` | 健康检查 | 否 |

### 状态码约定

| 码 | 含义 | 使用场景 |
|---|---|---|
| 200 | OK | 查询/修改成功 |
| 201 | Created | POST 新建成功，返回新 id |
| 302 | Found | 表单提交后重定向回页面（PRG） |
| 400 | Bad Request | 请求体缺失或字段为空 |
| 401 | Unauthorized | 缺少或错误的 token |
| 404 | Not Found | 任务不存在 / 路由不存在 |
| 405 | Method Not Allowed | 路由存在但不支持该方法 |

### 调用示例

```python
import requests

BASE = 'http://127.0.0.1:5000'
H = {'X-token': 'dev'}

requests.get(BASE + '/tasks', headers=H)                                  # 列表
requests.post(BASE + '/tasks', json={'text': '写代码'}, headers=H)         # 新建 → 201
requests.put(BASE + '/tasks/3', json={'text': '改个名'})                   # 修改
requests.patch(BASE + '/tasks/3/done')                                    # 翻转完成
requests.delete(BASE + '/tasks/3')                                        # 删除
requests.get(BASE + '/search', params={'keyword': '代码'})                 # 搜索
```

## 目录结构

```
week13/
├── server.py            # 全部路由
├── client_test.py       # 接口测试脚本
├── templates/
│   └── index.html       # 页面模板
└── README.md
```

## 已知限制（下一阶段改进）

- **页面路由没有认证**：局域网内任何人可增删任务（API 已有 token 门禁）
- **token 是共享密钥**：非按用户签发，无过期、无撤销
- **无 HTTPS**：token 在明文网络下可被截获
- **无 CSRF 防护**：表单提交可被第三方站点伪造
- **无分页/软删除**：数据量大时应补充
- **debug 需保持关闭**：`app.run(debug=False)`，避免调试器暴露

## 学习轨迹

这个项目是 18 周学习的合成体：命令行 CRUD（第 1–6 周）→ pytest（第 7 周）→
SQL/依赖注入（第 8–11 周）→ pandas（第 12 周）→ Flask API 与模板（第 13–16 周）→
认证与部署（第 17–19 周）。
