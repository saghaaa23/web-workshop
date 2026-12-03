from .views import *
from django.urls import path


urlpatterns = [
    path('home/<str:name>', home,name='home.Page'),
    #path('specialities/', listSpecialities, name='listSpecialities'),
    path('specialities/', ListSpecialityView.as_view(), name='listSpecialities'),
    path('specialities/create/', AddSpecialityView.as_view(), name='addSpeciality'),

    path('specialities/<int:id>', detailSpeciality, name='detailSpeciality')
]