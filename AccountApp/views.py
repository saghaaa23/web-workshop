from django.shortcuts import render
from django.http import Http404, HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from AccountApp.models import Speciality

def home(req,name):
    return HttpResponse(f"<h1>Welcome {name} !!!!!!!!</h1>")
# Create your views here.


#def listSpecialities(request):
#    liste = Speciality.objects.all()
#    return render(request, "accounts/liste.html",
#                  {'specialities': liste})

class ListSpecialityView(ListView):
    model = Speciality
    template_name = "accounts/liste.html"
    context_object_name = "specialities"

class AddSpecialityView(CreateView):
    model = Speciality
    template_name = "accounts/form.html"
    fields = '__all__'
    success_url =reverse_lazy('listSpecialities')


def detailSpeciality(req, id):
    try:
        speciality = Speciality.objects.get(pk=id)
        liste_doctors = speciality.doctors.all()
    except Speciality.DoesNotExist:
        raise Http404("Doc not found")

    return render(req, "accounts/detail_speciality.html",
                      {'spec': Speciality, 'doctors': liste_doctors})
