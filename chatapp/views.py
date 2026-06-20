from django.shortcuts import render
from django.http import JsonResponse
import ollama

# Define the connection to your Dockerized Ollama instance
# 'host.docker.internal' handles the connection if Django is ALSO in Docker.
# Use 'http://localhost:11434' if Django runs locally on your host machine.
OLLAMA_CLIENT = ollama.Client(host='http://host.docker.internal:11434')
MODEL_NAME = 'llama3.2'

def chatbot(request):
    if request.method == "POST":
        user_message = request.POST.get("message", "").strip()
        
        if not user_message:
            return JsonResponse({"error": "Empty message"}, status=400)
            
        try:
            # Query the Ollama container
            response = OLLAMA_CLIENT.chat(
                model=MODEL_NAME,
                messages=[{'role': 'user', 'content': user_message}]
            )
            
            # Extract the string response
            ai_response = response['message']['content']
            return JsonResponse({"response": ai_response})
            
        except Exception as e:
            return JsonResponse({"error": f"Failed to connect to Ollama: {str(e)}"}, status=500)

    # GET request renders the template page
    return render(request, "chatapp/chatbot.html")