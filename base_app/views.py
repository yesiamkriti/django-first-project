from django.shortcuts import render
def home(req):
    return render(req,'base_app/home.html')
    # Create your views here.
