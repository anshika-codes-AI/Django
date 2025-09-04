from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from books import views as book_views
from books.views import logout_view


urlpatterns = [
    path('', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('admin/', admin.site.urls),
    path('books/', include('books.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', logout_view, name='logout'),
]