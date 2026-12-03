from datetime import timedelta
from django.contrib import admin
from django.utils import timezone
from .models import Appointment
# Register your models here.
#admin.site.register(Appointment)
# Register your models here.
# admin.site.register(Appointment)
 
# class AppointmentAdminPers(admin.ModelAdmin):
#     list_display=("reason","status","duration_minutes","appointment_date")
# admin.site.register(Appointment,AppointmentAdminPers)





class DateAppointmentFilter(admin.SimpleListFilter):
    title="Date RDV"
    parameter_name="filter"
    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'upcoming app'),
            ('week', 'This Week'),
        )
    def queryset(self, request, queryset):
        today = timezone.now()
        if self.value() == 'today':
            return queryset.filter(appointment_date=today)
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=today)
        if self.value() == 'week':
            start=today - timedelta (days=today.weekday())
            end=start + timedelta (days=6)
            return queryset.filter(appointment_date__range=(start, end))



@admin.action(description="Maake them confirmed")
def confirmed_appointments(model, req, queryset):
    queryset.update(status='CONFIRMED') 



@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions=[confirmed_appointments]
    list_display=('reason', 'status', 'appointment_date', 'doctor', 'patient')
    list_filter=('status', 'appointment_date', 'doctor', 'patient')
    list_editable=('status',)
    search_fields=('status','reason')
    ordering=('-appointment_date',)
    list_per_page= 2
    fieldsets=(
        ('Description',{
            'fields':('reason','prescription','status')
        }),
        ('Date + Duration',{
            'fields':('appointment_date','duration_minutes')
        }),
        ('Patients / Doctors',{
            'fields':('doctor','patient')
        }),
        ('Planification',{
            'fields':('created_at','updated_at')
    
        })
    )
    readonly_fields=('created_at','updated_at')