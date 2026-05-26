from idlelib.pyshell import usage_msg

from django.urls import path
from. import views

urlpatterns = [
    path('',views.function1,name='fun'),
    path('first',views.function2,name='fun2'),
    path('form',views.add_form,name='fun3'),
]



from django.shortcuts import (render)

# create your views here.
def home(request): 1 usage
    return render(request,  'template_name')
    
