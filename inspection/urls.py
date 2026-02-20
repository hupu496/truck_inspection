from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('start/', views.start_inspection, name='start_inspection'),
    path('capture/<int:inspection_id>/<int:parameter_id>/', 
         views.capture_parameter, name='capture_parameter'),
    path('upload-image/', views.upload_image, name='upload_image'),
    path('result/<int:inspection_id>/', 
         views.inspection_result, name='inspection_result'),
    path('report/<int:inspection_id>/', 
         views.generate_report, name='generate_report'),
]