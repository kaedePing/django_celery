# -*- coding: utf-8 -*-
"""
@Time    : 2026/3/16 15:02
@Author  : kaede
@Email   : flowerslanguage@126.com
@File    : main.py
@Description: 文件功能描述
"""
from celery import Celery
import os

# 读取Django的配置，
os.environ["DJANGO_SETTINGS_MODULE"] = "django_celery.settings"
# "redis://127.0.0.1:6379/1"
# 创建celery对象，并指定配置
app = Celery("kaede", backend="redis://127.0.0.1:6379/10")
# app = Celery("meiduo")
# celery项目配置： worker代理人，指定任务存储到哪里区。
app.config_from_object('celery_tasks.config')
# 加载可用的任务
app.autodiscover_tasks([
    'celery_tasks.sms',
])