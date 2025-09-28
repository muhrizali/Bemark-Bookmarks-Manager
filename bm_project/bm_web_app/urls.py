from django.urls import path
from . import views

app_name = 'bm_web_app'

urlpatterns = [
    path("", views.index, name="index"),
    path("testing/", views.testing, name="test"),
    path("testing/<int:test_num>", views.testing_dynamic, name="test"),
]