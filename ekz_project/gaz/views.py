from django.shortcuts import render

# Create your views here.
def index(request):
    context = {
        'title' : 'Проект gaz'
    }
    return render(request, 'gaz/index.html', context)

def page2(request):
    context = {
        'title' : '52 52'
    }
    return render(request, 'gaz/page2.html', context)