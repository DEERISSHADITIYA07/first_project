from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns=[
    path('sample',views.don,name='sample'),#if we keep the quotes empty that path will only execute, if we type something on the quote that will not execute
    path('main',views.boss,name='main'),


    path('request',views.result,name='result'),
    path('form',views.form,name='form'),
    path('delete/<int:id>',views.delete_id,name='delete'),
    path('update/<int:id>',views.update_id,name='update'),
    path('register',views.register_page,name='register'),
    path("",views.login_page,name='login'),
    path('logout',views.logout_page,name='logout'),
  
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)