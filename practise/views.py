from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'calculator.html')


def calculator(request):
    no1 = (request.GET.get('no1'))
    no2 = (request.GET.get('no2'))

    operation = request.GET.get('operation')
    if():
        pass
    elif operation == 'add':
        result = (no1 + no2) 
        return HttpResponse(f"You chose addition {result}")

    elif operation == 'sub':
        result = (no1 - no2)
        return HttpResponse(f"You chose addition {result}")

    elif operation == 'multi':
        result = (no1 * no2)
        return HttpResponse(f"You chose addition {result}")

    elif operation == 'div':
        result = (no1 // no2)
        return HttpResponse(f"You chose addition {result}")

    else:
        return HttpResponse("Please select an operation")