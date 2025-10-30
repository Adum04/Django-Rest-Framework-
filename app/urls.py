from django.urls import path
from .views import *

urlpatterns = [
    path("blogs/", BlogListCreate.as_view(), name="blog-list"),
    path("blogs/<int:pk>/", BlogDetail.as_view(), name="blog-detail"),
]
