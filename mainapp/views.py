from django.shortcuts import render
from .models import *



# Create your views here.



#----------------------------------------------------------------Defining the PAGES ----------------------------------------------------------------

'''MAIN-PAGES VIEWS'''
def MainIndexPage(request):
      return render(request, "main.html")


def HandleLogin(request):
      return render(request,'eres/pages/page-login.html')

'''SUPER-ADMIN VIEWS'''


def superAdminLogin(request):
      return render(request,'superAdmin/index.html')



def approve_doctor_list(request):
      doctors = Doctors.objects.filter().values()
      responseArray = []
      for data in doctors:
            if Registration_requests.objects.filter(id=data['registration_requests_id_id']) is not None:
                  if Registration_requests.objects.filter(id=data['registration_requests_id_id']).values()[0]['verification_status']:
                        otherInfo = User.objects.filter(id=data['user_id_id']).values()[0]
                        keyAyyay = ['name', 'number', 'email']
                        valArray = [otherInfo['name'], otherInfo['phone_number'], otherInfo['email']]
                        count = 0
                        for key in keyAyyay:
                              data[key] = valArray[count]
                              count +=1
                        speciality_name = Specialities.objects.filter(id=data['speciality_id_id']).values()[0]
                        data['speciality_name'] = speciality_name['name']
                        print(data)
                        responseArray.append(data)
      return render(request,'superAdmin/ApprovedoctorList.html',{"responseArray":responseArray})


def disapprove_doctor_list(request):
      doctors = Doctors.objects.filter().values()
      responseArray = []
      for data in doctors:
            if Registration_requests.objects.filter(id=data['registration_requests_id_id']) is not None:
                  if not Registration_requests.objects.filter(id=data['registration_requests_id_id']).values()[0]['verification_status']:
                        otherInfo = User.objects.filter(id=data['user_id_id']).values()[0]
                        keyAyyay = ['name', 'number', 'email']
                        valArray = [otherInfo['name'], otherInfo['phone_number'], otherInfo['email']]
                        count = 0
                        for key in keyAyyay:
                              data[key] = valArray[count]
                              count +=1
                        speciality_name = Specialities.objects.filter(id=data['speciality_id_id']).values()[0]
                        data['speciality_name'] = speciality_name['name']
                        print(data)
                        responseArray.append(data)
      return render(request,'superAdmin/DisApprovedoctorList.html',{"responseArray":responseArray})



def approve_hospital_list(request):
      responseArray = []
      hospitals = Hospital.objects.filter().values()
      for data in hospitals:
            if data['verification_status']:
                  responseArray.append(data)
      return render(request,'superAdmin/ApproveHospitalList.html',{"responseArray":responseArray})



def disapprove_hospital_list(request):
      responseArray = []
      hospitals = Hospital.objects.filter().values()
      for data in hospitals:
            if not data['verification_status']:
                  responseArray.append(data)
      return render(request,'superAdmin/DisApproveHospitalList.html',{"responseArray":responseArray})




def speciality_List(request):
      responseArray = []
      speciality = Specialities.objects.filter().values()
      for data in speciality:
            responseArray.append(data)
      return render(request,'superAdmin/SpecialityList.html',{"responseArray":responseArray})



def add_speciality(request):

      return render(request,'superAdmin/AddSpeciality.html')


def banner_List(request):
      responseArray = []
      return render(request,'superAdmin/bannerList.html',{"responseArray":responseArray})



def add_banner(request):

      return render(request,'superAdmin/addBanner.html')


''' AGENT-DASHBOARD VIEWS'''


def AgentOnBoardDashBoard(request):
      return render(request, "Agent-onboarding/AgentOnboard.html")

def HospitalOnboard(request):
      return render(request, "Agent-onboarding/hospital-onboarding.html")

def DoctorOnboard(request):
      responseArray = []
      speciality = Specialities.objects.filter().values()
      for data in speciality:
            responseArray.append(data)
      return render(request, "Agent-onboarding/doctor-onboarding.html",{'responseArray' : responseArray})


'''DOCTOR-DASHBOARD VIEWS'''

def DoctorLogin(request):
      return render(request,'Doctor/index.html')




'''HOSPITAL-DASHBOARD VIEWS'''


def HospitalDashboard(request):
      return render(request,'Hospital-Dashboard/index.html')

def AddDoctorToHospital(request):
      responseArray = []
      speciality = Specialities.objects.filter().values()
      for data in speciality:
            responseArray.append(data)
      return render(request,'Hospital-Dashboard/addHospitalDoctor.html',{'responseArray' : responseArray})



def HospitalDoctorsList(request):
      doctors = Doctors.objects.filter().values()
      responseArray = []
      for data in doctors:
            if Registration_requests.objects.filter(id=data['registration_requests_id_id']) is not None:
                  if Registration_requests.objects.filter(id=data['registration_requests_id_id']).values()[0]['verification_status']:
                        otherInfo = User.objects.filter(id=data['user_id_id']).values()[0]
                        keyAyyay = ['name', 'number', 'email']
                        valArray = [otherInfo['name'], otherInfo['phone_number'], otherInfo['email']]
                        count = 0
                        for key in keyAyyay:
                              data[key] = valArray[count]
                              count +=1
                        speciality_name = Specialities.objects.filter(id=data['speciality_id_id']).values()[0]
                        data['speciality_name'] = speciality_name['name']
                        print(data)
                        responseArray.append(data)
      return render(request,'Hospital-Dashboard/hospitalDoctorsList.html',{'responseArray' : responseArray})



#----------------------------------------------------------------Defining Functions ----------------------------------------------------------------






