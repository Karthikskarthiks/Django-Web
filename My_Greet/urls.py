from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import *

urlpatterns = [
    path('add/', Add_page.as_view()),
    path('get/', Get_Page.as_view()),
    path('update/<int:id>/', Update_page.as_view(),name='update'),
    path('delete/<int:id>/', Delete_page.as_view(), name='delete'),
]  

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)