import json
import requests

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


def home(request):
    return render(request, "chat/index.html")


@csrf_exempt
def chat_api(request):
    if request.method != "POST":
        return JsonResponse(
            {"error": "POST request required"},
            status=405
        )

    try:
        data = json.loads(request.body)

        model = data.get("model", "llama3")
        prompt = data.get("message", "")

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        response.raise_for_status()

        result = response.json()

        return JsonResponse({
            "response": result.get("response", "")
        })

    except requests.exceptions.ConnectionError:
        return JsonResponse({
            "response": "Ollama server is not running. Start it with: ollama serve"
        })

    except Exception as e:
        return JsonResponse({
            "response": str(e)
        })