from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

import json
import requests


def home(request):
    return render(request, "chat/index.html")


@csrf_exempt
def chat_api(request):

    if request.method != "POST":
        return JsonResponse({"response": "POST only"})

    try:
        data = json.loads(request.body)
        message = data.get("message", "")

        response = requests.post(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": message,
                "stream": False
            },
            timeout=120
        )

        result = response.json()

        return JsonResponse({
            "response": result.get("response", "")
        })

    except Exception as e:
        return JsonResponse({
            "response": str(e)
        })