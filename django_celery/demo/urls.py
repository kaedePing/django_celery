# -*- coding: utf-8 -*-
"""
@Time    : 2026/3/16 15:23
@Author  : kaede
@Email   : flowerslanguage@126.com
@File    : urls.py
@Description: 文件功能描述
"""
from django.urls import path
from .views import SendMSView, GetTaskRes

urlpatterns = [
    path('send/', SendMSView.as_view()),
    path('get', GetTaskRes.as_view()),
]
