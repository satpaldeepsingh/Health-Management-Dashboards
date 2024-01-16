from django.shortcuts import render, redirect
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, get_user_model
from django.http import HttpResponse
import requests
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
      url = 'http://13.200.255.129:8000/specialities/'
      result = requests.get(url, params=request.GET)
      if result.status_code == 200:
            data = result.json()
            print(type(data))
            responseArray = data['data']
      context =  {'responseArray' : responseArray}
      return render(request, "Agent-onboarding/doctor-onboarding.html", context)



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
            "page_title":"Approved Hospitals"
      }
      url = 'http://13.200.255.129:8000/hospitals/'
      result = requests.get(url, params=request.GET)
      if result.status_code == 200:
            data = result.json()
            print(type(data))
            responseArray = data['data']["verified_hospitals"]
      context =  {'responseArray' : responseArray}
      print(context)
      return render(request,'superAdmin/ApproveHospitalList.html',context)

def disapprove_hospital_list(request):
      context={
        "page_title":"Approved Hospitals"
    }
      url = 'http://13.200.255.129:8000/hospitals/'
      result = requests.get(url, params=request.GET)
      if result.status_code == 200:
            data = result.json()
            print(type(data))
            responseArray = data['data']["unverified_hospitals"]
      context =  {'responseArray' : responseArray}
      print(context)
      return render(request,'superAdmin/DisApproveHospitalList.html',context)

def speciality_List(request):
      url = 'http://13.200.255.129:8000/specialities/'
      result = requests.get(url, params=request.GET)
      if result.status_code == 200:
            data = result.json()
            print(type(data))
            responseArray = data['data']
      context =  {'responseArray' : responseArray}
      print(context)
      return render(request,'superAdmin/SpecialityList.html', context)



def add_speciality(request):

      return render(request,'superAdmin/AddSpeciality.html')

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
import json

# @csrf_exempt
# def checktestAPI(request):
#       if request.method == 'POST':
#             DocumentsTypes = request.POST.get('DocumentsTypes')
#             DocumentsFiles = request.POST.get('DocumentsFiles')
#             name = request.POST.get('name')
#             image = request.POST.get('image')
#             speciality_id = request.POST.get('speciality_id')
#             address = request.POST.get('address')
#             years_of_experience = request.POST.get('years_of_experience')
#             education = request.POST.get('education')
#             fees = request.POST.get('fees')
#             phone_number = request.POST.get('phone_number')
#             print(json.load(DocumentsFiles))
#             print(DocumentsTypes, DocumentsFiles, name, image, speciality_id, address, years_of_experience, education, fees, phone_number)