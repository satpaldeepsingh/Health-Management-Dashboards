from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Specialities)
admin.site.register(Hospital)
admin.site.register(Symptoms)
admin.site.register(Doctors)
admin.site.register(Banner)
admin.site.register(User)
admin.site.register(Roles)
admin.site.register(Registration_requests)
admin.site.register(Registration_request_documents)