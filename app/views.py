from django.shortcuts import render
from django.views.generic import View,FormView,TemplateView
from django.http import HttpResponse

from app.forms import *
# Create your views here.


class Country(View):
    def get(self,request):
        return HttpResponse('This is class based view')







class TopicInsertByFV(FormView):
    form_class=TopicMF           #crate form for specified class
                                #it will create form and send to this html page
    
    template_name='TopicInsertByFV.html'   #send it to this templates

    def form_valid(self,form):#once post method get activated , form collect the data validate it and we save it manually
        form.save()
        return HttpResponse('topic object inserted')
    



class displayInfo(TemplateView):
    template_name="displayInfo.html"

    def get_context_data(self, **kwargs):
        ecd=super().get_context_data(**kwargs)    
        ecd['name']="prime"
        ecd["age"]=20
        ecd["marks"]=99.99

        return ecd



class CountryInfo(TemplateView):
    template_name="countryInfo.html"

    def get_context_data(self, **kwargs):
        ecd=super().get_context_data(**kwargs)
        ecd["eco"]=CountryMF()
        return ecd
    
    def post(self,request):
        cd=CountryMF(request.POST)
        if(cd.is_valid()):
            cd.save()
            return HttpResponse('country data saved')
        return HttpResponse("invalid data")



