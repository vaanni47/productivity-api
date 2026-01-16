import json
from django.http import JsonResponse
from .models import Task

def task_list(request):
    if request.method == "GET":
        tasks = Task.objects.all()
        data = []

        for task in tasks:
            data.append({
                "id": task.id,
                "title": task.title,
                "completed": task.completed
            })

        return JsonResponse(data, safe=False)

    if request.method == "POST":
        body = json.loads(request.body)
        task = Task.objects.create(
            title=body["title"],
            completed=False
        )
        return JsonResponse({
            "id": task.id,
            "title": task.title,
            "completed": task.completed
        })
def perform_create(self, serializer):
    serializer.save(user=self.request.user)



