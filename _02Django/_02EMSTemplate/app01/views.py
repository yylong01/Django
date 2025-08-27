from django.shortcuts import render, redirect
from app01 import models

# Create your views here.


def depart_list(request):

    queryset = models.Deparment.objects.all()

    return render(request, "depart_list.html", {"queryset": queryset})


def depart_add(request):
    if request.method == "GET":
        return render(request, "depart_add.html")

    # 获取POAST提交数据
    title = request.POST.get("title")
    # 保存到数据库
    models.Deparment.objects.create(title=title)
    # 重定向回部门列表
    return redirect("/depart/list/")


def depart_delete(request):

    # 获取ID
    nid = request.GET.get('nid')
    # 删除
    models.Deparment.objects.filter(id=nid).delete()
    # 重定向到部门列表
    return redirect("/depart/list/")


def depart_edit(request, nid):
    if request.method == "GET":
        # 根据nid获取数据
        row_object = models.Deparment.objects.filter(id=nid).first()

        return render(request, "depart_edit.html", {"row_object": row_object})

    title = request.POST.get("title")
    models.Deparment.objects.filter(id=nid).update(title=title)
    # 重定向到部门列表
    return redirect("/depart/list/")


def user_list(request):

    # 获取所有用户列表
    queryset = models.UserInfo.objects.all()

    # 元组
    # print(obj.gender)
    # print(obj.get_gender_display())

    # 外键
    # print(obj.depart_id)
    # obj.depart  # 回根据id自动去关联的表中获取哪一行的数据



    return render(request, "user_list.html", {"queryset": queryset})


def user_add(request):
    if request.method == "GET":
        context = {
            'gender_choices': models.UserInfo.gender_choices,
            'depart_list': models.Deparment.objects.all()
        }
        return render(request, 'user_add.html', context)

    # 获取用户提交的数据
    user = request.POST.get('user')
    pwd = request.POST.get('pwd')
    age = request.POST.get('age')
    account = request.POST.get('ac')
    ctime = request.POST.get('ctime')
    gender = request.POST.get('gd')
    depart_id = request.POST.get('dp')

    # 添加到数据库中
    models.UserInfo.objects.create(
        name=user,
        password=pwd,
        age=age,
        account=account,
        create_time=ctime,
        gender=gender,
        depart_id=depart_id
    )
    return redirect("/user/list/")

















