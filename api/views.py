from django.shortcuts import render
from django.http import JsonResponse

def studentView(request):
    students = {
        'id' : 1,
        'name' : 'Kamlesh',
        'class' : 'Django'
    }
    return JsonResponse(students)
