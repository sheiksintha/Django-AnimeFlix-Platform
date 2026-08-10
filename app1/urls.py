from django.urls import path
from .views import *
urlpatterns = [
    path("",home,name='home'),
    path("about",about,name='abt'),
    path("contact",contact,name='ctct'),
    path("shows",shows,name='tv'),
    path("login",log,name='pic'),
    path("register",register,name='rst'),
    path("episode/<int:id>",episode,name='ep'),
    path("logout",elogt,name='logt'),
    path("dashboard/", admin_dashboard, name="dashboard"),
    path("add-anime/", add_anime, name="add_anime"),
    path("anime-list/", anime_list, name="anime_list"),
    path("edit-anime/<int:id>/", edit_anime, name="edit_anime"),
    path("delete-anime/<int:id>/", delete_anime, name="delete_anime"),
    path("add-anime/", add_anime, name="add_anime"),

]