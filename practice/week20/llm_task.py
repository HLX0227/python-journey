import sqlite3
import sys , os
import json
import re
from datetime import date
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'week10'))
import todo_db

from llm_first import call_llm_messages

def insert_task(conn,text,due=None):
    cur = conn.execute('INSERT INTO tasks (text,due) VALUES (?,?)',(text,due))
    conn.commit()
    return cur.lastrowid

def ensure_due_column():
    conn = sqlite3.connect(todo_db.DB)
    cols = [r[1] for r in conn.execute('PRAGMA table_info(tasks)')]
    if 'due' not in cols:
        conn.execute('ALTER TABLE tasks ADD COLUMN due TEXT')
        conn.commit()
    conn.close()

SYSTEM_PROMPT = """你是一个 TODO 任务解析器。把用户的一句话转成 JSON，只输出 JSON，不要解释、不要 markdown 围栏。
今天是 {today}。
输出格式:
{{"text":"任务内容","due":"YYYY-MM-DD HH:MM 或 null"}}

规则:
-相对时间(明天/今天/后天)按今天的日期推算
-没说时间则 due 为 null
- text 只保留任务本身，去掉"提醒我/记得/帮我/我要"这类前缀
"""

def extract_json(text):
    if not text:
        return None
    text = text.strip()
    text = re.sub(r'^```(?:json)?|```$','',text,flags=re.M).strip()
    start,end = text.find('{'),text.rfind('}')
    if start == -1 or end == -1:
        return None
    try:
        return json.loads(text[start:end+1])
    except json.JSONDecoderError:
        return None

def call_llm_with_system(user_text):
    system = SYSTEM_PROMPT.replace('{today}', date.today().isoformat())
    return call_llm_messages([
        {'role': 'system', 'content': system},
        {'role': 'user', 'content': user_text},
    ])

def validate_task(data):
    if not isinstance(data,dict):
        return None
    text = str(data.get('text','')).strip()
    if not text:
        return None
    due = data.get('due')
    due = str(due).strip() if due else None
    return {'text':text,'due':due}

def nl_to_task(user_text):
    raw = call_llm_with_system(user_text)
    data = extract_json(raw)
    task = validate_task(data)
    if task is None:
        print('解析失败,模型原样输出:',raw)
        return None
    ensure_due_column()
    conn = sqlite3.connect(todo_db.DB)
    cur = conn.execute('INSERT INTO tasks (text,due) VALUES (?,?)',
                       (task['text'],task['due']))
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return {'id':new_id,**task}

if __name__ == '__main__':
    print(nl_to_task("下周一上午十点开会"))
