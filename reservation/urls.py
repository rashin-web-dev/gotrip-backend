
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static

from apps.accounts.Serializers import MyTokenObtainPairView
from rest_framework_simplejwt.views import (
    
    TokenRefreshView,
    # TokenObtainPairView
)

# # DRF YASG
# from rest_framework import permissions
# from drf_yasg.views import get_schema_view
# from drf_yasg import openapi

# schema_view = get_schema_view(
#     openapi.Info(
#         title="Djoser API",
#         default_version="v1",
#         description="REST implementation of Django authentication system. djoser library provides a set of Django Rest Framework views to handle basic actions such as registration, login, logout, password reset and account activation. It works with custom user model.",
#         contact=openapi.Contact(email="contact@snippets.local"),
#         license=openapi.License(name="BSD License"),
#     ),
#     public=True,
#     permission_classes=(permissions.AllowAny,),
# )
urlpatterns = [
    path('admin/', admin.site.urls),
    path('rest/', include('rest_framework.urls')),  #login
    # path('auth/', include('djoser.urls')),
    # path('auth/', include('djoser.urls.authtoken')),
    path('api/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # re_path(
    #     r"^api/v1/docs/$",
    #     schema_view.with_ui("swagger", cache_timeout=0),
    #     name="schema-swagger-ui",
    # ),
    # path("api/v1/", include("apps.accounts.urls")),
    # path("api/v1/", include("djoser.urls")),
    # path("api/v1/", include("djoser.urls.jwt")),
    path('accounts/', include('apps.accounts.urls', namespace='Accounts')),
    path('roomsAPI/', include('apps.rooms.urls', namespace='RoomsAPI')),
    path('foodsAPI/', include('apps.foods.urls', namespace='FoodsAPI')),
    path('blogAPI/', include('apps.blog.urls', namespace='BlogAPI')),
    path('', include('apps.hotel.urls', namespace='HotelAPI')),
]


# Serve media files
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Serve static files during development
if settings.DEBUG:
    # This serves files collected by collectstatic from STATIC_ROOT
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

    # If you still face issues, you might need to explicitly serve from STATICFILES_DIRS too.
    # This part is often redundant if STATIC_ROOT is correctly configured and populated,
    # but can help in complex setups or if collectstatic missed something.
    for static_dir in settings.STATICFILES_DIRS:
        # Ensure the directory actually exists before trying to serve from it.
        # The warning suggests 'fontawesome' might not exist.
        # You might want to check or remove 'fontawesome' from STATICFILES_DIRS if it's not needed or doesn't exist.
        urlpatterns += static(settings.STATIC_URL, document_root=static_dir)