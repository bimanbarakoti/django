from django.shortcuts import render

def home(request):
    context = {
        'title': 'Home',
        'message': 'Welcome to Home Page'
    }
    return render(request, 'temp/home.html', context)

def about(request):
    context = {
        'title': 'About US',
        'message': 'We are dedicated team providing educational solutions.',
        'description': 'Our mission is to simplify student management.'
    }
    return render(request, 'temp/about.html', context)

def student_entry(request):
    context = {
        'title': 'This is Student Entry',
        
    }
    return render(request, 'temp/student_entry.html', context)

def student_list(request):
    context = {
        'title': 'Student List',
        'message': 'List of all students'
    }
    return render(request, 'temp/student_list.html', context)

# Create your views here.
