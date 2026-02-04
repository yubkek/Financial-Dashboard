from django.urls import path

from . import views

urlpatterns = [
    path("", views.view_home, name="home"),
    path("index", views.index, name="index"),
    path("spent", views.spent_view, name="spent"),
    path("gain", views.gain_view, name="gain"),
    path("overview", views.overview_view, name="overview"),
    path("recent-transactions", views.recent_transactions_view, name="recent_transactions"),
    path("set-balance", views.set_initial_balance, name="set_balance"),
]