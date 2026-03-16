# -*- coding: utf-8 -*-
"""
@Time    : 2026/3/16 15:16
@Author  : kaede
@Email   : flowerslanguage@126.com
@File    : tasks.py
@Description: 文件功能描述
"""
from celery_tasks.main import app
import time


@app.task
def send(a, b):
    print(a, b)

    time.sleep(20)

    return {'value': 'success'}
