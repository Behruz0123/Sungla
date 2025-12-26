from django.urls import path
from blog.views import index,glasses,contact,about,shop,detail
urlpatterns = [
    path('',index,name='index'),
    path('glasses',glasses,name='glasses'),
    path('contact',contact,name='contact'),
    path('about',about,name='about'),
    path('shop',shop,name='shop'),
    path('detail/<int:id>', detail, name='detail'),
]