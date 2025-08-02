from django.shortcuts import render
from my_app.models import Blog    #to inport model from another app
from my_app.views.main_view import edit_blog, Create_blog

def index1(request):
    blog = Blog.objects.all()
    return render(request,'main/index1.html',{'blog':blog})