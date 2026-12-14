import sqlite3
import sys , os
import json
import re
from datetime import date
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'week10'))
import todo_db

from llm_first import call_llm_messages

# 往 tasks 表插入一条任务（要求 due 列已存在），返回新任务的 id
def insert_task(conn,text,due=None):
    cur = conn.execute('INSERT INTO tasks (text,due) VALUES (?,?)',(text,due))
    conn.commit()
    return cur.lastrowid          # lastrowid 就是 AUTOINCREMENT 生成的新 id

# 兼容老库：tasks 表还没有 due 列就补上，否则带 due 的 INSERT 会报错
def ensure_due_column():
    conn = sqlite3.connect(todo_db.DB)
    cols = [r[1] for r in conn.execute('PRAGMA table_info(tasks)')]   # PRAGMA 每行的 r[1] 是列名
    if 'due' not in cols:
        conn.execute('ALTER TABLE tasks ADD COLUMN due TEXT')
        conn.commit()
    conn.close()

# 系统提示词：约定模型扮演解析器、输出格式和取词规则；{today} 留到运行时替换成真实日期
# 注意：这里是普通字符串而不是 format/f-string，所以 {{ }} 不会被还原成单个大括号
SYSTEM_PROMPT = """你是一个 TODO 任务解析器。把用户的一句话转成 JSON，只输出 JSON，不要解释、不要 markdown 围栏。
今天是 {today}。
输出格式:
{{"text":"任务内容","due":"YYYY-MM-DD HH:MM 或 null"}}

规则:
-相对时间(明天/今天/后天)按今天的日期推算
-没说时间则 due 为 null
- text 只保留任务本身，去掉"提醒我/记得/帮我/我要"这类前缀
示例：
用户：明天开会
输出：{"text": "开会", "due": "2026-12-09 09:00"}

规则补充：text 只保留任务本身，去掉"提醒我/记得/帮我/我要"这类前缀。
"""

# 从模型输出里抠出 JSON：去掉代码围栏、截取第一个 { 到最后一个 }，解析失败返回 None
def extract_json(text):
    if not text:
        return None
    text = text.strip()
    text = re.sub(r'^```(?:json)?|```$','',text,flags=re.M).strip()   # 干掉 ```json ... ``` 包裹
    start,end = text.find('{'),text.rfind('}')
    if start == -1 or end == -1:
        return None               # 一个括号都没有，肯定不是 JSON
    try:
        return json.loads(text[start:end+1])
    except json.JSONDecoderError:      # BUG: 正确名字是 json.JSONDecodeError
        return None

# 把今天的日期填进系统提示词，再拼成 system + user 两条消息交给模型
def call_llm_with_system(user_text):
    system = SYSTEM_PROMPT.replace('{today}', date.today().isoformat())   # YYYY-MM-DD 格式
    return call_llm_messages([
        {'role': 'system', 'content': system},
        {'role': 'user', 'content': user_text},
    ])

# 校验模型给的 dict：text 必须非空，due 统一成字符串或 None
def validate_task(data):
    if not isinstance(data,dict):
        return None                # 模型给了数组/字符串之类，直接判失败
    text = str(data.get('text','')).strip()
    if not text:
        return None                # 任务内容为空则视为解析失败
    due = data.get('due')
    due = str(due).strip() if due else None    # 没给时间（None 或空串）就统一成 None
    return {'text':text,'due':due}

# 一句话 → 任务：调模型解析、校验，通过后入库并返回带 id 的 dict
def nl_to_task(user_text):
    raw = call_llm_with_system(user_text)   # 模型原始文本输出
    data = extract_json(raw)                 # 抠出 JSON → dict
    task = validate_task(data)               # 清洗成 {text, due}
    if task is None:
        print('解析失败,模型原样输出:',raw)
        return None
    ensure_due_column()                      # 首次运行时补上 due 列
    conn = sqlite3.connect(todo_db.DB)
    cur = conn.execute('INSERT INTO tasks (text,due) VALUES (?,?)',
                       (task['text'],task['due']))
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return {'id':new_id,**task}              # **task 把 text、due 一起展开进来


if __name__ == '__main__':
    print(nl_to_task("下周一上午十点开会"))
