from django.shortcuts import render
from django.views.generic import TemplateView,FormView
from .models import CustomUser
from django.urls import reverse_lazy
from .forms import Loginform,ContactForm
from django.contrib.auth import login,authenticate
from django.contrib.auth import backends

# Create your views here.
class HomeView(TemplateView):
    template_name = "core/index.html"


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["user"] = self.request.user 
        return context
    
    

class LoginFormView(FormView):
    form_class = Loginform
    template_name = 'core/email-login.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']
        remember_me = form.cleaned_data['password']
        user = authenticate(self.request,username = email,password = password)
        if user:
            login(self.request,user)
            if remember_me:
                self.request.session.set_expiry(None)
            else:
                self.request.session.set_expiry(0)
                
            return super().form_valid(form)
        
        else:
            form.add_error(None,'Email or Password incorrect')
            return self.form_invalid(form)
    