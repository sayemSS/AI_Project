from django.shortcuts import render

def chatbot_page(request):
    return render(request, 'index.html')
