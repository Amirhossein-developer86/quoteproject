from django.urls import path
from . import views


urlpatterns = [
    path('', views.quote_view, name="quote"),
    path('quotes/', views.quotes_list_view, name="quotes_list"),
]
