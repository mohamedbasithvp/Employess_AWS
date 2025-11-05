from django.shortcuts import render, redirect
from . models import Employess
from . serializer import EmpSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.models import User

# Create your views here.
def retrive(request):
    datails=Employess.objects.all()
    return render(request, 'index.html', {'datails': datails})

def add(request):
    if request.method=='POST':
        name=request.POST.get('name')
        place=request.POST.get('place')
        phone=request.POST.get('phone')
        gender=request.POST.get('gender')
        salery=request.POST.get('salery')
        Employess.objects.create(name=name, place=place, phone=phone, gender=gender, salery=salery)
        return redirect('home')
    return render(request, 'add.html')

def edit(request, pk):
    data=Employess.objects.get(pk=pk)
    if request.method=='POST':
        data.name=request.POST.get('name')
        data.place=request.POST.get('place')
        data.phone=request.POST.get('phone')
        data.gender=request.POST.get('gender')
        data.salery=request.POST.get('salery')
        data.save()
        return redirect('home')
    return render(request, 'edit.html', {'data':data})

def delete(request , pk):
    data=Employess.objects.get(pk=pk)
    data.delete()
    return redirect('home')

def user_login(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')
            
def user_register(request):
    if request.method=='POST':
        # first_name=request.POST['first_name']
        # second_name=request.POST['second_name']
        username=request.POST['username']
        password=request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username is already taken')
            return redirect('register/')

        user=User.objects.create_user(username=username, password=password)
        user.save()
        messages.success(request, 'Account created succesfully')
        return redirect('login')
    return render(request, 'register.html')

def user_logout(request):
    logout(request)
    return redirect('login')

@api_view(['GET','POST'])
def drf_fetching_all(request):
    if request.method=='POST':
        data=request.data
        myserializer=EmpSerializer(data=data)
        if myserializer.is_valid():
            myserializer.save()
            return Response(myserializer.data)
        return Response(myserializer.errors)
    
    elif request.method=='GET':
        model=Employess.objects.all()
        myserializer=EmpSerializer(model, many=True)
        return Response(myserializer.data)
    
@api_view(['GET', 'PUT', 'DELETE'])
def drf_single(request, pk):
    model=Employess.objects.get(pk=pk)
    if request.method=='GET':
        serializer=EmpSerializer(model, many=False)
        return Response(serializer.data)
    elif request.method=='PUT':
        data=request.data
        serializer=EmpSerializer(model, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    elif request.method=='DELETE':
        model.delete()
        return Response(status=204)