from django.shortcuts import render,redirect,get_object_or_404
from ..models import Blog
from ..models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def index(request):
    blog = Blog.objects.all()
    # if not blog:
    #     return render(request,'main/index.html',{'message':"No blogs available"})

    return render(request,'main/index.html',{'blog':blog})



@login_required
def Create_blog(request):
    errors = {}
    if request.method == 'POST':
        title = request.POST.get('title')
        category = request.POST.get('category')
        image = request.FILES.get('image')
        description = request.POST.get('description')
        
        if not title:
            errors['title'] = "Title is required"
        
        if not category:
            errors['category'] = "Category is required"
        
        if not description:
            errors['description'] = "Description is required"
        
        if not image:
            errors['image'] = "Image field is empty"
        
        if errors:
            return render(request,'main/Create_blog.html',{'errors':errors,'data':request.POST})
        
        # Blog(title=title,description=description,category=category)
        # Blog.save()
        
        Blog.objects.create(
            title=title,
            category=category,
            image=image,
            description=description,
            author=request.user   #login vaya paxi matra blog add garnu milne
        )
        return redirect('index')
        #return render(request,'main/create_blog.html',{'message':"Blog posted successfully"})
        
    return render(request,'main/Create_blog.html')

def single_page(request,id):
    blog = Blog.objects.get(id=id)
    return render(request,'main/single_page.html',{'blog':blog})

def edit_blog(request,id):
    blog = get_object_or_404(Blog, id=id)  #data haru get garnu
    if request.method == 'POST':
        title = request.POST.get('title')
        category = request.POST.get('category')
        image = request.FILES.get('image')
        description = request.POST.get('description')
        
        if blog.author != request.user: #if author ra user ko id same xaina vane
            messages.error(request,"You are not the authorize user!!")
            return redirect('single',id=blog.id)
        else:
            blog.title = title
            blog.category = category
            if image:
                blog.image = image
            blog.description = description
            blog.save()
            return redirect('single', id=blog.id)
    return render(request,'main/edit_blog.html',{'blog':blog})


def delete_blog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    if blog.author == request.user:
        blog.delete()
        return redirect('index')
    else:
        messages.error(request,"You are not authorize to delete this!!")
        return redirect('single',id=blog.id) 
    
def user_profile(request,user_id):
    errors = {}
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        
        if not username:
            errors['username'] = "Username is required"
        # elif User.objects.filter(username=username).exists():
        #     errors['username'] = "Username already exists"

        if not email:
            errors['email'] = "Email is required"
        
        if errors:
            return render(request,'main/user_profile.html',{'errors':errors})
        
        user.username = username
        user.email = email
        user.first_name = first_name
        user.last_name = last_name
        user.save()
        messages.success(request,'Profile updated successfully!!')
        return render(request,'main/user_profile.html',{'message':"Profile updated successfully"})
              
    return render(request,'main/user_profile.html',{'user':user})

def change_password(request,user_id):
    errors =  {}
    user = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        
        if not current_password:
            errors['current_password'] = "Current password is required "
        elif not user.check_password(current_password):
            errors['current_password'] = "Current password is incorrect"

        if not new_password:
            errors['new_password'] = "New password is requitred!"
        elif not confirm_password:
            errors['confirm_password'] = "Confirm password is required"
        elif new_password != confirm_password:
            errors['confirm_password'] = "Confirm password does not match"
        elif current_password == new_password == confirm_password:
            errors['confirm_password']  = "Current and new password is same"
        
        if errors:
            return render(request,'main/change_password.html',{'errors':errors,'data':request.POST})
        
        try:
            user.set_password(new_password)
            user.save()
            messages.success(request,'Password changed successfully!')
            return redirect('index')
        except Exception as e:
            errors['confirm_password'] = f"Failed to change password{e}"
            return render(request,'main/change_password.html',{'errors':errors})
        
    return render(request,'main/change_password.html')
