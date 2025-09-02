from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('report-lost/', views.dashboard, name='report_lost'),
    path('report-found/', views.report_found_item, name='report_found'),
    path('lost-items/', views.lost_items_list, name='lost_items'),
    path('found-items/', views.found_items_list, name='found_items'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('mark-found/<int:item_id>/', views.mark_item_found, name='mark_found'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path("delete-lost-item/<int:item_id>/", views.delete_lost_item, name="delete_lost_item"),
    path('test-email/', views.test_email, name='test_email'),
]