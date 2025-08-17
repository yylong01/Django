from django.shortcuts import render, HttpResponse

# Create your views here.

def index(request):
    return HttpResponse("欢迎使用")

def user_list(request):
    return render(request, "user_list.html")

def tpl(request):
    name = "小哈"
    roles = ["保安", "CEO", "队长"]
    user_info = {"name": "小子", "salary": "10000", "role": "CEO",}
    return render(request, "tpl.html", {"n1": name, "n2": roles, "n3": user_info})

