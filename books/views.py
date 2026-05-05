from django.shortcuts import render

def home(request):
    return render(request, 'home.html')
def add(request):
    return render(request, 'add.html')
def booklist(request):
    return render(request, 'booklist.html')
