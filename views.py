import json
import requests

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def chat(request):
    if request.method == "POST":

        data = json.loads(request.body)
        prompt = data.get("message", "")

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()

        return JsonResponse({
            "response": result.get("response", "")
        })

    return JsonResponse({"error": "POST only"})
