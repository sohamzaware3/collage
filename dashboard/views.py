from django.shortcuts import render


# Create your views here.


def dash(request):
    context={
        'soham':'soham'
    }
    
    
    
    return render(request,'dashboard/dash.html',context)