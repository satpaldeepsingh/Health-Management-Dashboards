from django.shortcuts import render, redirect
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, get_user_model
from django.http import HttpResponse
# Create your views here.



#----------------------------------------------------------------Defining the PAGES ----------------------------------------------------------------

def MainIndexPage(request):
      return render(request, "main.html")

def superAdminLogin(request):
      return render(request,'superAdmin/index.html')

def DoctorLogin(request):
      return render(request,'Doctor/index.html')

def HospitalOnboard(request):
      return render(request, "Agent-onboarding/hospital-onboarding.html")

def DoctorOnboard(request):
      return render(request, "Agent-onboarding/doctor-onboarding.html")



def approve_doctor_list(request):
    context={
        "page_title":"Doctors"
    }
    return render(request,'superAdmin/ApprovedoctorList.html',context)

def disapprove_doctor_list(request):
    context={
        "page_title":"Doctors"
    }
    return render(request,'superAdmin/DisApprovedoctorList.html',context)

def approve_hospital_list(request):
    context={
        "page_title":"Doctors"
    }
    return render(request,'superAdmin/ApproveHospitalList.html',context)

def disapprove_hospital_list(request):
    context={
        "page_title":"Doctors"
    }
    return render(request,'superAdmin/DisApproveHospitalList.html',context)



#----------------------------------------------------------------Defining Functions ----------------------------------------------------------------







@csrf_exempt
def login(request):
      if request.method == 'POST':
            email = request.POST.get('email')
            password = request.POST.get('password')
            user =get_user_model().objects.get(email=email)
            userCheck = authenticate(username=user, password=password)
            if userCheck is not None:
                  if userCheck.is_superuser:
                        return redirect('/super-admin/',{'userCheck': userCheck})
                  else:
                        return redirect('/doctor-dashboard/',{'userCheck': userCheck})
            else:
                  return HttpResponse("User is None")
      return render(request,'eres/pages/page-login.html')

