from django.urls import path
from . import views

app_name = 'prepapp'

urlpatterns = [
    path('',views.memberIndex.as_view(),name='index'),
    path('create',views.memberCreate.as_view(),name='create'),
    path('update/<int:pk>',views.memberUpdate.as_view(),name='updateForm'),
    path('delete/<int:pk>',views.memberDelete.as_view(),name='deleteForm'),
    path('prep/<int:id>',views.memberPrep.as_view(),name='prep'),
    path('success/<int:pk>',views.success.as_view(),name='success')
]