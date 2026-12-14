from asyncio import timeout

from flask import Flask, jsonify, request, render_template
import sqlite3
import sys
import os
# 要把哪个文件夹里的模块拿来用，就先把它加进 sys.path，之后才能直接 import
PRACTICE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # .../practice
sys.path.append(os.path.join(PRACTICE_DIR, 'week10'))    # 为了 todo_db
sys.path.append(os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'week20'))
import todo_db
from llm_task import nl_to_task, ensure_due_column
import requests
from flask import redirect,url_for
from functools import wraps

app = Flask(__name__)
app.json.ensure_ascii = False
TOKEN = os.environ.get('APP_TOKEN', 'dev')
def require_token(f):
    @wraps(f)
    def wrapper(*args,**kwargs):
        if request.headers.get('X-token') != TOKEN:
            return jsonify({'error':'未认证'}), 401
        return f(*args,**kwargs)
    return wrapper
@app.route('/')
def home():
    conn = sqlite3.connect(todo_db.DB)
    conn.row_factory = sqlite3.Row
    rows = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    return render_template('index.html', tasks=rows)


@app.route('/tasks', methods=['GET', 'POST', ])
@require_token
def tasks():
    if request.method == 'POST':
        token = request.headers.get('X-token')
        if token != '我的口令':
            return jsonify({'error':'未认证'}), 401
    # 处理 POST 请求：创建新任务
    if request.method == 'POST':
        # 解析请求体中的 JSON 数据，silent=True 表示解析失败时返回 None 而非抛出异常
        data = request.get_json(silent=True)
        # 校验：JSON 为空，或 text 字段不存在，或 text 内容为空白字符串，均返回 400 错误
        if not data or not data.get('text','').strip():
            return jsonify({'error':'任务内容不能为空'}), 400
        conn = sqlite3.connect(todo_db.DB)
        cur = conn.execute('INSERT INTO tasks (text) VALUES (?)', (data['text'].strip(),))
        conn.commit()
        new_id = cur.lastrowid
        conn.close()
        return jsonify({'id': new_id, 'text': data['text'].strip()}),201
    conn = sqlite3.connect(todo_db.DB)
    conn.row_factory = sqlite3.Row
    rows = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    # 将每行转为字典后序列化为 JSON 数组返回
    return jsonify([dict(r) for r in rows])

@app.route('/tasks/<int:task_id>')
def one_task(task_id):
    conn = sqlite3.connect(todo_db.DB)
    conn.row_factory = sqlite3.Row
    row = conn.execute('SELECT * FROM tasks where id = ?',(task_id,)).fetchone()
    conn.close()
    if row is None:
        return jsonify({'error': '任务不存在'}), 404
    return jsonify(dict(row))
@app.route('/search')
def search():
    kw = request.args.get('keyword', '')
    conn = sqlite3.connect(todo_db.DB)
    conn.row_factory = sqlite3.Row
    # 使用 LIKE 模糊匹配搜索包含关键词的任务
    rows = conn.execute('SELECT * FROM tasks WHERE text like ?', ('%' + kw + '%',)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])
@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def del_task_api(task_id):
    conn = sqlite3.connect(todo_db.DB)
    conn.row_factory = sqlite3.Row
    cur = conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    deleted = cur.rowcount
    conn.commit()
    conn.close()
    if deleted == 0:
        return jsonify({'error': '任务不存在'}), 404
    return jsonify({'deleted': deleted})

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.get_json(silent=True)
    if not data or not data.get('text', '').strip():
        return jsonify({'error': '任务内容不能为空'}), 400      # 安检在门口
    conn = sqlite3.connect(todo_db.DB)
    cur = conn.execute('UPDATE tasks SET text = ? WHERE id = ?',
                       (data['text'].strip(), task_id))
    conn.commit()
    changed = cur.rowcount                                      # cur 记账，
    conn.close()
    if changed == 0:
        return jsonify({'error': '任务不存在'}), 404            # 查户口在里屋
    return jsonify({'id': task_id, 'text': data['text'].strip()})

@app.route('/tasks/<int:task_id>/done', methods=['PATCH'])
def toggle_done(task_id):
    conn = sqlite3.connect(todo_db.DB)
    cur = conn.execute('UPDATE tasks SET done = 1-done WHERE id = ?', (task_id,))
    conn.commit()
    changed = cur.rowcount
    conn.close()
    if changed == 0:
         return jsonify({'error': '任务不存在'}), 404
    row = sqlite3.connect(todo_db.DB)
    row.row_factory = sqlite3.Row
    item = row.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()
    row.close()
    return jsonify(dict(item))
@app.route('/plain')
def plain():
    conn = sqlite3.connect(todo_db.DB)
    rows = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    html = '<ul>'
    for r in rows:
        html = html + '<li>' + r[1] + '</li>'
    html = html + '</ul>'
    return html

@app.route('/add',methods = ['POST'])
def add_form():
    text = request.form.get('text','').strip()
    if text:
        conn = sqlite3.connect(todo_db.DB)
        conn.execute('INSERT INTO tasks (text) VALUES (?)', (text,))
        conn.commit()
        conn.close()
        return redirect(url_for('home'))

@app.route('/toggle/<int:task_id>', methods=['POST'])
def toggle_form(task_id):
    conn = sqlite3.connect(todo_db.DB)
    conn.execute('UPDATE tasks SET done = 1-done WHERE id = ?',(task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('home'))

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_form(task_id):
    conn = sqlite3.connect(todo_db.DB)
    conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('home'))

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

@app.route('/nl', methods=['POST'])
def nl_add():
    text = request.form.get('text','').strip()
    if text:
        task = nl_to_task(text)
        if task is None:
            print('AI添加失败',text)
    return redirect(url_for('home'))


if __name__ == '__main__':
    ensure_due_column()
    app.run(host='0.0.0.0',port=5000,debug=False)
    print('LLM KEY 已加载:', bool(os.environ.get('LLM_API_KEY')))




