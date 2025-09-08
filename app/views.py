from django.shortcuts import render

# Create your views here.
def if_condition(request):
    d={'a':200}
    return render(request,'if_condition.html',d)

def ifelse_condition(request):
    d={'a':200,'b':300}
    return render(request,'ifelse_condition.html',d)

def elif_condition(request):
     d={'a':200,'b':200}
     return render(request,'elif_condition.html',d)

def nestedif_condition(request):
    d={'a':1000,'b':800,'c':2000}
    return render(request,'nestedif_condition.html',d)
