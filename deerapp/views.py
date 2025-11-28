from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def don(request):
    return render(request,'sample.html')
@login_required
def boss(request):
    return render(request,'main.html')

from .models import movie
@login_required
def result(request):
    data=movie.objects.all()
    if request.method=='POST':
        moviename=request.POST['moviename']
        desc=request.POST['desc']
        image=request.FILES['image']
        movie.objects.create(moviename=moviename,desc=desc,image=image)
        send_mail(
        subject="HEY THIS IS FROM RESULT PAGE",
        message=f"""
        you recieved a new message from your portfolio

        NAME : {moviename},
        DESCRIPTION : {desc}

        """,
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=['premas1511@gmail.com'],
        fail_silently=False,
     )
        return redirect('result')

    return render(request,'result.html',{'data':data})
@login_required
def form(request):
    return render(request,'form.html')
@login_required
def delete_id(request,id):
    del_item=movie.objects.get(id=id)
    print(del_item)
    del_item.delete()
    return redirect('result')
@login_required
def update_id(request,id):
    update_item = movie.objects.get(id=id)
    if request.method =='POST':
        moviename = request.POST['moviename']
        desc = request.POST['desc']
        image = request.FILES.get('image')
        if moviename:
            update_item.moviename = moviename
        if desc:
            update_item.desc = desc
        if image:
            update_item.image = image
        update_item.save()
        return redirect('result')
    return render(request,'update.html',{'data':update_item})

def register_page(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get("email")
        password=request.POST.get("password")
        cpassword=request.POST.get("cpassword")

        if password!=cpassword:
            messages.error(request,"password does not match")
            return redirect("register")
        if User.objects.filter(username=username).exists():
            messages.error(request,"usernsame already exists")
            return redirect("register")
        
        user=User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Registration successfull please login")
        return redirect("login")
    return render(request, 'register.html')

def login_page(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")

        user = authenticate(request,username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("form")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")
    send_mail(
        subject= "SMTP SAMPLE RUN",
        message=f"THIS MAIL IS RECIEVED at the time of rendering the login page",
        from_email= settings.EMAIL_HOST_USER,
        recipient_list=["premas1511@gmail.com"],
        fail_silently=False,
        )
    
    return render(request, 'login.html')

@login_required
def logout_page(request):
    logout(request)
    return redirect('login')