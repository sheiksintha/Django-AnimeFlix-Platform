from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login,authenticate,logout
from .models import Contact,Shows
from django.contrib.auth.decorators import login_required


# Create your views here.
def home(request):
    print(request.user)
    return render(request,"index.html")
def about(request):
    return render(request,"about.html")

def contact(request):
    if request.method=="POST":
        nam=request.POST.get("name")
        emai=request.POST.get("email")
        sub=request.POST.get("subject")
        mes=request.POST.get("message")
        print(nam)
        print(emai)
        print(sub)
        print(mes)
        Contact.objects.create(fullname=nam,email=emai,sub=sub,mes=mes).save()

    return render(request,"contact.html")

def shows(request):
    search = request.GET.get('search')
    print(request.user)
    if search:
      if request.user.is_authenticated:
        data = Shows.objects.filter(name__icontains=search,user=request.user)
      else:
            data = Shows.objects.filter(name__icontains=search)

    else:
        print(request.user.username!="")
        if request.user.is_authenticated:
            data = Shows.objects.filter(user=request.user)
        else:
            data = Shows.objects.all()
    content = {
        "Show": data
    }

    return render(request, 'show.html', content)
def log(request):
    if request.method == "POST":
        usr = request.POST.get("usr")
        pas = request.POST.get("pas")

        user = authenticate(username=usr, password=pas)

        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect("dashboard")  

            return redirect("home")   # Go to home page for all users

        else:
            messages.error(request, "Incorrect username or password")
            return redirect("pic")

    return render(request, "login.html")
def elogt(request):
    logout(request)
    return redirect(log )
    

def register(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get("email")
        password=request.POST.get("password")
        confirm_password=request.POST.get("confirm_password")
        print(username)
        print(email)
        print(password)
        print(confirm_password)
        if User.objects.filter(username=username).exists():
            messages.error(request,"Username already exists")
            return redirect(register)
        elif password!=confirm_password:
            messages.error(request,"Please enter correct password")
            return redirect(register)
        User.objects.create_user(username=username,password=password)
        return redirect(log)

    return render(request,"register.html")
def episode(request,id):
    print(id)
    try:
        a=Shows.objects.get(id=id)
        return render(request,"episode.html",{"sh":a})
    except:
        return redirect(shows)
    # return render(request,"episode.html")

@login_required
def admin_dashboard(request):

    if not request.user.is_superuser:
        return redirect("home")

    context={

        "total_users":User.objects.count(),

        "total_animes":Shows.objects.count(),

    }

    return render(request,"admin/dashboard.html",context)

@login_required
def add_anime(request):
    return render(request, "admin/add_anime.html")
@login_required
def anime_list(request):

    if not request.user.is_superuser:
        return redirect("home")

    animes = Shows.objects.all()

    return render(request, "admin/anime_list.html", {
        "animes": animes
    })
@login_required
def edit_anime(request, id):

    if not request.user.is_superuser:
        return redirect("home")

    anime = get_object_or_404(Shows, id=id)

    if request.method == "POST":

        anime.name = request.POST.get("name")
        anime.genre = request.POST.get("genre")

        if request.FILES.get("img"):
            anime.img = request.FILES.get("img")

        anime.save()

        return redirect("anime_list")

    return render(request, "admin/edit_anime.html", {
        "anime": anime
    })
@login_required
def delete_anime(request, id):

    if not request.user.is_superuser:
        return redirect("home")

    anime = get_object_or_404(Shows, id=id)
    anime.delete()

    return redirect("anime_list")
@login_required
def add_anime(request):

    if not request.user.is_superuser:
        return redirect("home")

    if request.method == "POST":

        Shows.objects.create(

            user=request.user,

            name=request.POST.get("name"),

            genre=request.POST.get("genre"),

            img=request.FILES.get("img")

        )

        return redirect("anime_list")

    return render(request,"admin/add_anime.html")