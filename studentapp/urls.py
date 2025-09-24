from django.urls import path,include
from rest_framework.routers import DefaultRouter

from studentapp import api_fbv
from studentapp.generic_api import StudentListCreate, StudentRetrieveUpdateDestroy

urlpatterns = [
    #    path('admin/', admin.site.urls),
    path('fbv/students',api_fbv.student_list_create,name="fbv_student_list_create"),
    path('fbv/students/<int:pk>', api_fbv.student_detail_update_delete, name="fbv_student_detail"),
    path('fbv/courses', api_fbv.course_list_create, name="fbv_course_list_create"),
    path('fbv/courses/<int:pk>', api_fbv.course_detail_update_delete, name="fbv_course_detail"),

    #generics

    # path('generic/students/',StudentListCreate.as_view(),name="generic_list_create"),
    # path('generic/students/<int:pk>',StudentRetrieveUpdateDestroy.as_view(),name="generic_retrieve"),
]
