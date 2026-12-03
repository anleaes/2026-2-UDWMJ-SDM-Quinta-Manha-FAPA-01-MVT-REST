from django.shortcuts import render, get_object_or_404, redirect
from .forms import PersonForm
from .models import Person
from .serializer import PersonSerializer
from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.decorators import login_required

# Create your views here.


@login_required(login_url='/contas/login/')
def list_persons(request):
    template_name = 'persons/list_persons.html'
    persons = Person.objects.filter()
    return render(request, template_name, {'persons': persons})


class PersonViewSet(viewsets.ModelViewSet):
    queryset = Person.objects.all()
    serializer_class = PersonSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]