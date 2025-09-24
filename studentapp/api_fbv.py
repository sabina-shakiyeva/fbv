from django.db.models import Q
from rest_framework import status
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from rest_framework.response import Response

from studentapp.models import Student, Course
from studentapp.serializers import StudentSerializer, CourseSerializer


@api_view(['GET','POST'])
def student_list_create(request):
    if request.method == 'GET':
        qs=Student.objects.select_related('course').all()
        serializer=StudentSerializer(qs,many=True)
        return Response(serializer.data)

    #POST
    serializer=StudentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','PATCH','DELETE'])
def student_detail_update_delete(request,pk:int):
    student = get_object_or_404(Student.objects.select_related('course'), pk=pk)

    if request.method == 'GET':
        serializer=StudentSerializer(student)
        return Response(serializer.data)

    if request.method in ('PUT','PATCH'):
        partial=(request.method == 'PATCH')
        serializer=StudentSerializer(student, data=request.data, partial=partial)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    student.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET','POST'])
def course_list_create(request):
    if request.method == 'GET':
        q=request.query_params.get('q')
        qs=Course.objects.all()
        if q:
            qs=qs.filter(Q(name__icontains=q)|Q(content__icontains=q))
        serializer=CourseSerializer(qs,many=True)
        return Response(serializer.data)
    serializer=CourseSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','PATCH','DELETE'])
def course_detail_update_delete(request,pk:int):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'GET':
        serializer=CourseSerializer(course)
        return Response(serializer.data)
    if request.method in ('PUT','PATCH'):
        partial=(request.method == 'PATCH')
        serializer=CourseSerializer(course, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    course.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
