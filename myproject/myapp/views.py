from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student
from .serializer import StudentSerializer
from django.shortcuts import get_object_or_404



class StudentAPI(APIView):
    def get(self, request):
        student=Student.objects.all()            #object created
        id=request.query_params.get('id') # variable made
        names=request.query_params.get('name')
        age=request.query_params.get('age')
        limit=request.query_params.get('limit')
        if id:
            student=student.filter(id=id)
        if names:
            student=student.filter(names__icontains=names) 
        if age:
            student=student.filter(age=age)
        if limit:
            student=student[:int(limit)]    
        serializer=StudentSerializer(student ,many=True)
        return Response(serializer.data) #data is a method
    
    def post(self,request):
        serializer=StudentSerializer(data=request.data) # data is a new variable created
        if serializer.is_valid(): 
            serializer.save()
            return Response(serializer.data,status=200)
        return Response(serializer.errors,status=400)
            #return Response({"message": "The data is successfylly saved in databased"})
        #return Response({"error": "The data is not successfylly saved in databased"})

    def put(self,request): # only change the name
        student_id= request.data.get('id')
        if not student_id:
            return Response({"message": 'The id not found'})
        student = get_object_or_404(Student,id=student_id)
        serializer=StudentSerializer(student, data=request.data) # data is a new variable created
        if serializer.is_valid(): 
            serializer.save()
            return Response(serializer.data,status=200)
        return Response(serializer.errors,status=400)
    

    def patch(self,request):
        student_id= request.data.get('id')
        if not student_id:
            return Response({"message": 'The id not found'})
        student = get_object_or_404(Student,id=student_id)
        serializer=StudentSerializer(student, data=request.data, partial=True) # data is a new variable created
        if serializer.is_valid(): 
            serializer.save()
            return Response(serializer.data,status=200)
        return Response(serializer.errors,status=400)
    
    def delete(self,request):
        student_id =request.query_params.get('id')
        if not student_id:
            return Response({"message": 'The id not found'})
        student=get_object_or_404(Student, id=student_id)
        student.delete()
        return Response({"message": 'The data is successfully deleted'})

            
        

        


            




