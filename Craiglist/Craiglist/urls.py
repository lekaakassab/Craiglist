from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views

from listings.views import home, listing_detail, new_listing

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', home, name='home'),

    path('listing/<int:id>/', listing_detail, name='listing_detail'),

    path('newlisting/', new_listing, name='new_listing'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),
]