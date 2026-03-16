import json

from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

from django.views import View
from celery_tasks.sms.tasks import send
from celery_tasks.main import app


class SendMSView(View):
    def get(self, request):
        result = send.delay("张三", 6279)
        return HttpResponse("任务id:{}".format(result))


class GetTaskRes(View):
    def get(self, request):
        task_id = request.GET.get('task_id')
        print('任务id:', task_id)
        res = check_task_status(task_id)
        return HttpResponse("任务状态:{}".format(json.dumps(res)))


def check_task_status(task_id):
    """
    根据任务ID查询任务状态
    :param task_id: Celery任务ID（字符串格式）
    :return: 状态信息（是否完成、结果/异常）
    """
    # 通过任务ID创建 AsyncResult 对象
    result = app.AsyncResult(task_id)

    # 核心状态判断
    status_info = {
        "task_id": task_id,
        "status": result.status,  # 原始状态值（PENDING/RUNNING/SUCCESS/FAILURE等）
        "is_completed": result.ready(),  # 是否完成（无论成功/失败，只要结束就返回True）
        "is_successful": result.successful(),  # 是否成功完成
        "result": None,
        "error": None
    }

    # 获取任务结果（如果成功）
    if result.successful():
        status_info["result"] = result.result
    # 获取异常信息（如果失败）
    elif result.failed():
        status_info["error"] = str(result.exception)

    return status_info
