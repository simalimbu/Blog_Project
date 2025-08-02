from django.urls import path
from .views.main_view import index,Create_blog,single_page,edit_blog,delete_blog,user_profile,change_password
from .views.auth_view import login_page,register_page,logout_page

urlpatterns = [
    path('',index,name="index"),
    path('login/',login_page,name="login"),
    path('register/',register_page,name="register"),
    path('logout/',logout_page,name="logout"),
    path('create/',Create_blog,name="create"),
    path('single/<int:id>',single_page,name="single"),
    path('edit/<int:id>',edit_blog,name="edit"),
    path('delete/<int:blog_id>',delete_blog,name="delete"),
    path('profile/<int:user_id>',user_profile,name="profile"),
    path('password/<user_id>',change_password,name="password")
]
