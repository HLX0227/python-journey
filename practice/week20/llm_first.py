import requests
import os
import time
import sqlite3
import todo_db
import json
import re

API_KEY = os.environ.get('LLM_API_KEY')
BASE_URL = 'https://open.bigmodel.cn/api/paas/v4/chat/completions'
MODEL = 'GLM-4.5-Air'


def call_llm_messages(messages,temperature=0.1,retries = 3):
    if not API_KEY:
        print("没读到 LLM_API_KEY")
        return None
    for i in range(retries):
        resp = requests.post(
            BASE_URL,
            headers={'Authorization':f'Bearer {API_KEY}'},
            json = {'model':MODEL,'messages':messages,'temperature':temperature},
            timeout = 30,
        )
        if resp.status_code == 200:
            return resp.json()['choices'][0]['message']['content']
        if resp.status_code == 429:
            wait = 2**i
            print(f'第{i+1}次:系统繁忙,{wait}秒次后重试')
            time.sleep(wait)
            continue
        print('请求失败',resp.status_code,resp.text[:300])
        return None
    print('重试次数已用尽,稍后再试')
    return None

def call_llm(user_text):
    return call_llm_messages([{'role': 'user', 'content': user_text}])

if __name__ == '__main__':
    print(call_llm('请用一句话解释什么是python的字典'))

