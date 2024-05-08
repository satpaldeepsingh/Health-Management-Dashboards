from django.shortcuts import render
from .models import *
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from django.conf import settings
from django.db.models import Subquery
from django.db.models import Count
# Create your views here.


#----------------------------------------------------------------Defining the PAGES ----------------------------------------------------------------



'''CHECK '''
imageUrl = settings.BASE_URL + 'images/'
print(imageUrl)

def Check(request):
      role_data = getattr(request, 'role_data', {})
      data = role_data.get('data', None)

      return data


'''MAIN-PAGES VIEWS'''
def MainIndexPage(request):
      return render(request, "main.html")


def HandleLogin(request):
      return render(request,'eres/pages/page-login.html')











'''SUPER-ADMIN VIEWS'''


def superAdminLogin(request):
      responseArray = []
      res = dict()
      doctors = Doctors.objects.filter().values("user_id_id__name", "address", "registration_requests_id__verification_status")
      appointMents = Doctor_appointments.objects.filter().values("id", "user_id_id__name", "doctor_id_id__user_id_id__name")
      patients = Doctor_appointments.objects.filter().values("user_id_id__name", "created_at", "appointment_summary", "appointment_date", "id", "user_id_id__address")

      doctorsArray = []
      for data in doctors:
            if data['registration_requests_id__verification_status']:
                  doctorsArray.append(data)
      res['Doctors'] = doctorsArray
      appointmentsArray = []
      for data in appointMents:
            appointmentsArray.append(data)
      res['Appointments'] = appointmentsArray
      patientsArray = []
      for data in patients:
            patientsArray.append(data)
      res['Patients'] = patientsArray
      print(res)
      responseArray.append(res)
      return render(request,'superAdmin/index.html', {"responseArray":responseArray})


def approve_doctor_list(request):
      doctors = Doctors.objects.filter().values()
      responseArray = []
      for data in doctors:
            data.update(delete=False)
            if Registration_requests.objects.filter(id=data['registration_requests_id_id']) is not None:
                  if Registration_requests.objects.filter(id=data['registration_requests_id_id']).values()[0]['verification_status']:
                        otherInfo = User.objects.filter(id=data['user_id_id']).values()[0]
                        if data['hospital_id_id']:
                              hospitalInfo = Hospital.objects.filter(id=data['hospital_id_id']).values('name')[0]
                              data['hospital'] = hospitalInfo['name']
                        else:
                              data['hospital'] = None
                        keyAyyay = ['name', 'number', 'email', 'location']
                        valArray = [otherInfo['name'], otherInfo['phone_number'], otherInfo['email'], otherInfo['address']]
                        data['image'] = imageUrl + data['image']
                        count = 0
                        for key in keyAyyay:
                              data[key] = valArray[count]
                              count +=1
                        speciality_name = Specialities.objects.filter(id=data['speciality_id_id']).values()[0]
                        data['speciality_name'] = speciality_name['name']
                        if User.objects.filter(id=data['user_id_id']).exists():
                              user = User.objects.filter(id=data['user_id_id']).values('delete')
                              data['delete'] = user[0]['delete']
                        responseArray.append(data)
      return render(request,'superAdmin/ApprovedoctorList.html',{"responseArray":responseArray})



def disapprove_doctor_list(request):
      doctors = Doctors.objects.filter().values()
      responseArray = []
      for data in doctors:
            data.update(delete=False)
            if Registration_requests.objects.filter(id=data['registration_requests_id_id']) is not None:
                  if not Registration_requests.objects.filter(id=data['registration_requests_id_id']).values()[0]['verification_status']:
                        otherInfo = User.objects.filter(id=data['user_id_id']).values()[0]
                        if data['hospital_id_id']:
                              hospitalInfo = Hospital.objects.filter(id=data['hospital_id_id']).values('name')[0]
                              data['hospital'] = hospitalInfo['name']
                        else:
                              data['hospital'] = None
                        keyAyyay = ['name', 'number', 'email', 'location']
                        valArray = [otherInfo['name'], otherInfo['phone_number'], otherInfo['email'], otherInfo['address']]
                        data['image'] = imageUrl + data['image']

                        count = 0
                        for key in keyAyyay:
                              data[key] = valArray[count]
                              count +=1
                        speciality_name = Specialities.objects.filter(id=data['speciality_id_id']).values()[0]
                        data['speciality_name'] = speciality_name['name']
                        if User.objects.filter(id=data['user_id_id']).exists():
                              user = User.objects.filter(id=data['user_id_id']).values('delete')
                              data['delete'] = user[0]['delete']
                        responseArray.append(data)
      return render(request,'superAdmin/DisApprovedoctorList.html',{"responseArray":responseArray})



def approve_hospital_list(request):
      responseArray = []
      hospitals = Hospital.objects.filter().values()
      for data in hospitals:
            data.update(delete=False)
            if data['verification_status']:
                  data['image'] = imageUrl + data['image']
                  if User.objects.filter(id=data['user_id_id']).exists():
                        user = User.objects.filter(id=data['user_id_id']).values('delete')
                        data['delete'] = user[0]['delete']
                  responseArray.append(data)
      return render(request,'superAdmin/ApproveHospitalList.html',{"responseArray":responseArray})



def disapprove_hospital_list(request):
      responseArray = []
      hospitals = Hospital.objects.filter(verification_status = False).values()
      for data in hospitals:
            data.update(delete=False)
            if not data['verification_status']:
                  data['image'] = imageUrl + data['image']
                  if User.objects.filter(id=data['user_id_id']).exists():
                        user = User.objects.filter(id=data['user_id_id']).values('delete')
                        data['delete'] = user[0]['delete']
                  responseArray.append(data)
      return render(request,'superAdmin/DisApproveHospitalList.html',{"responseArray":responseArray})




def speciality_List(request):
      responseArray = []
      speciality = Specialities.objects.filter().values()
      for data in speciality:
            data['image'] = imageUrl + data['image']

            responseArray.append(data)
      return render(request,'superAdmin/SpecialityList.html',{"responseArray":responseArray})




def add_speciality(request):

      return render(request,'superAdmin/AddSpeciality.html')



def banner_List(request):
      responseArray = []
      bannarData = Banner.objects.filter().values()
      for data in bannarData:
            data['image'] = imageUrl + data['image']
            responseArray.append(data)
      print(responseArray)
      return render(request,'superAdmin/bannerList.html',{"responseArray":responseArray})




def add_banner(request):
      return render(request,'superAdmin/addBanner.html')



def Admin_HospitalOnboard(request):
      return render(request, "superAdmin/HospitalOnboard.html")



def Admin_DoctorOnboard(request):
      responseArray = []
      speciality = Specialities.objects.filter().values()
      for data in speciality:
            responseArray.append(data)
      return render(request, "superAdmin/DoctorOnboard.html",{'responseArray' : responseArray})



def Admin_addSymptoms(request):
      responseArray = []
      speciality = Specialities.objects.filter().values()
      for data in speciality:
            responseArray.append(data)
      return render(request, "superAdmin/addSymptoms.html",{'responseArray' : responseArray})



def Admin_SymptomsList(request):
      responseArray = []
      symptoms = Symptoms.objects.filter().values()
      for data in symptoms:
            data['image'] = imageUrl + data['image']

            responseArray.append(data)
      return render(request, "superAdmin/SymptomsList.html",{'responseArray' : responseArray})



def Admin_AddLab(request):
      return render(request, "superAdmin/AddLab.html")

def LabList(request):
      responseArray = []
      labs = Lab_centers.objects.all().values()
      for data in labs:
            data.update(lab_image = imageUrl + data['image'])
            user = User.objects.filter(id=data['user_id_id']).values()
            data.update(user[0])
            responseArray.append(data)
      return render(request, "superAdmin/LabList.html", {'responseArray' : responseArray})

def Admin_CategoryLabtest(request):
      return render(request, "superAdmin/CategoryLabtest.html")


def Admin_createlabtest(request):
      responseArray = []
      lab_test_categories = Lab_test_categories.objects.filter().values()
      for data in lab_test_categories:
            responseArray.append(data)
      return render(request, "superAdmin/createlabtest.html",{'responseArray' : responseArray})


def Admin_testforLab(request):
      responseArray = []
      centers = Lab_centers.objects.filter().values()
      tests = Lab_tests.objects.filter().values()
      for data in centers:
            responseArray.append(data)
      return render(request, "superAdmin/testforLab.html")


def Admin_patientAppointMentSlot(request):

      return render(request, "superAdmin/patientAppointMentSlot.html")


def All_Appointments(request):
      responseArray = []
      appointments = Doctor_appointments.objects.filter().values()
      for data in appointments:
            userDetails = User.objects.filter(id=data['user_id_id']).values()[0]
            data['name']=userDetails['name']
            data['image']= imageUrl + userDetails['image']
            data['email']=userDetails['email']
            data['phone_number']=userDetails['phone_number']
            doctorDetails = Doctors.objects.filter(id=data['doctor_id_id']).values('user_id__name')[0]
            data['doctor_name']=doctorDetails['user_id__name']
            responseArray.append(data)      
      return render(request, "superAdmin/All-Appointments.html", {'responseArray' : responseArray})


def AppointMentDetails(request, pk):
      responseArray = []
      PatientData = Doctor_appointments.objects.filter(id=pk).values()[0]
      AllDetails = User.objects.filter(id=PatientData['user_id_id']).values()[0]
      DoctorDetails = Doctors.objects.filter(id=PatientData['doctor_id_id']).values("user_id_id__name", 'speciality_id_id__name', 'education', 'about')[0]
      AllDetails['appointment_date'] = PatientData['appointment_date']
      AllDetails['doctor_name'] = DoctorDetails['user_id_id__name']
      AllDetails['doctor_speciality'] = DoctorDetails['speciality_id_id__name']
      AllDetails['doctor_education'] = DoctorDetails['education']
      AllDetails['doctor_about'] = DoctorDetails['about']
      AllDetails['appointment_summary'] = PatientData['appointment_summary']
      AllDetails['booking_status'] = PatientData['booking_status']
      responseArray.append(AllDetails)
      return render(request, "superAdmin/AppointMents_details.html", {'responseArray' : responseArray})


def Chemist_labs(request):
      responseArray = []
      chemists = Chemists.objects.filter().values()
      for data in chemists:
            data.update(delete=False)
            user = User.objects.filter(id=data['user_id_id']).values()[0]
            data['phone_number'] = user['phone_number']
            data['store_logo'] = imageUrl + data['store_logo']
            data['email'] = user['email']
            if User.objects.filter(id=data['user_id_id']).exists():
                  user = User.objects.filter(id=data['user_id_id']).values('delete')
                  data['delete'] = user[0]['delete']
            responseArray.append(data)
      return render(request, "superAdmin/ChemistList.html", {"responseArray":responseArray})


def AddChemist(request):
      return render(request, "superAdmin/AddChemist.html")

def AllPatients(request):
      patients = User.objects.filter(role_id_id__role_name="patient").values()
      return render(request, "superAdmin/allPatients.html", {"responseArray":patients})





def AgentsList(request):
      responseArray = []
      agents = User.objects.filter(role_id_id__role_name="agent").values()
      for data in agents:
            data['image'] = imageUrl + data['image']
            responseArray.append(data)
      return render(request, "superAdmin/AgentsList.html", {"responseArray":responseArray})


def AddAgent(request):
      return render(request, "superAdmin/AddAgent.html")


def DoctorProfiles(request, pk):
      responseArray = []
      doctorInfo = Doctors.objects.filter(id=pk).values("speciality_id_id__name", "address", "user_id_id__name", "user_id_id__email", "user_id_id__phone_number", "hospital_id_id", "hospital_id_id__name", "hospital_id_id__address", "hospital_id_id__user_id_id__phone_number", "hospital_id_id__user_id_id__address", "hospital_id_id__user_id_id__email")[0]
      responseArray.append(doctorInfo)
      appointMents = Doctor_appointments.objects.filter(doctor_id=pk).values("user_id_id__name", "created_at", "appointment_summary")
      doctorInfo['Appointments'] = []
      for appoint in appointMents:
            doctorInfo['Appointments'] = [appoint]
      return render(request, "superAdmin/DoctorProfiles.html", {"responseArray": responseArray})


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

from django.db.models import F

def PatientList(request):

      data = Check(request)
      doctorId = data['id']

      data = Doctor_appointments.objects.using("default").filter(doctor_id=doctorId).select_related('user_id').values(
            'user_id__id',
            'user_id__name',
            'user_id__email',
            'user_id__phone_number',
      ).distinct()

      # data = Doctor_appointments.objects.using("default").filter(doctor_id=1).select_related('user_id').values(
      #       'user_id__id',
      #       'user_id__name',
      #       'user_id__email',
      #       'user_id__phone_number',
      # ).distinct()

      return render(request, "Doctor/patients-List.html",{'responseArray' : data})


def AppointmentList(request):

      data = Check(request)
      doctorId = data['id']


      responseArray = []
      appointments = Doctor_appointments.objects.filter(doctor_id_id=doctorId).values()
      # appointments = Doctor_appointments.objects.filter(doctor_id_id=1).values()

      for data in appointments:
            userDetails = User.objects.filter(id=data['user_id_id']).values()[0]
            data['name']=userDetails['name']
            data['image']= imageUrl + userDetails['image']
            data['email']=userDetails['email']
            data['phone_number']=userDetails['phone_number']
            doctorDetails = Doctors.objects.filter(id=data['doctor_id_id']).values('user_id__name')[0]
            data['doctor_name']=doctorDetails['user_id__name']
            responseArray.append(data)      
      return render(request, "Doctor/appointments-List.html", {'responseArray' : responseArray})



def patientsDetails(request, pk):
      responseArray = []
      PatientData = Doctor_appointments.objects.filter(id=pk).values()[0]
      AllDetails = User.objects.filter(id=PatientData['user_id_id']).values()[0]
      
      AllDetails['appointment_date'] = PatientData['appointment_date']
      AllDetails['appointment_summary'] = PatientData['appointment_summary']
      AllDetails['booking_status'] = PatientData['booking_status']
      responseArray.append(AllDetails)
      print(AllDetails)
      return render(request, "Doctor/patients-details.html", {'responseArray' : responseArray})

def AppointmentDetailsView(request, pk):
      
      data = Check(request)
      doctorId = data['id']
      userDetails = User.objects.filter(id=pk).values("name", "address", "gender", "phone_number", "email", "created_at", "countries", "country_code")[0]
      Appointments = Doctor_appointments.objects.filter(doctor_id=doctorId).filter(user_id_id=pk).values("created_at", "appointment_type", "appointment_date", "appointment_summary", "booking_status").order_by('-created_at')
      userDetails['appointments'] = Appointments

      return render(request, "Doctor/appointment-details.html", {'responseArray' : userDetails})

def app_calender(request):
      context={
        "page_title":"Calendar"
      }
      return render(request, "eres/apps/app-calender.html",context)
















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
      data = Check(request)
      hospitalID = data['id']


      doctors = Doctors.objects.filter(hospital_id_id=hospitalID).values()
      print(doctors)
      responseArray = []
      for data in doctors:
            if Registration_requests.objects.filter(id=data['registration_requests_id_id']) is not None:
                  if Registration_requests.objects.filter(id=data['registration_requests_id_id']).values()[0]['verification_status']:
                        otherInfo = User.objects.filter(id=data['user_id_id']).values()[0]
                        keyAyyay = ['name', 'number', 'email']
                        valArray = [otherInfo['name'], otherInfo['phone_number'], otherInfo['email']]
                        data['image'] = imageUrl + data['image']
                        count = 0
                        for key in keyAyyay:
                              data[key] = valArray[count]
                              count +=1
                        speciality_name = Specialities.objects.filter(id=data['speciality_id_id']).values()[0]
                        data['speciality_name'] = speciality_name['name']
                        print(data)
                        responseArray.append(data)
      return render(request,'Hospital-Dashboard/hospitalDoctorsList.html',{'responseArray' : responseArray})


def AppointmentDetails(request):
      return render(request,'Hospital-Dashboard/appointmentDetails.html')



'''LABS-DASHBOARD VIEWS'''



def LabsDashboard(request):
      return render(request, "Labs/index.html")

'''CHEMIST-DASHBOARD VIEWS'''



def ChemistDashboard(request):
      return render(request, "Chemist/index.html")

#----------------------------------------------------------------API's Defining Functions ---------------------------------------------------------------->






#----------------------------------------------------------------API's Defining Functions ---------------------------------------------------------------->




















class GetDoctors(APIView):

    def get(self, request):
        doctors_list = Doctors.objects.all().values()
        for data in doctors_list:
              userDetails = User.objects.filter(id=data['user_id_id']).values()[0]
              data['name']=userDetails['name']
        data_list = list(doctors_list)
        return Response({"data": data_list}, status=status.HTTP_200_OK)


class getHospitals(APIView):

    def get(self, request):
        hospital_list = Hospital.objects.all().values()
        for data in hospital_list:
              userDetails = User.objects.filter(id=data['user_id_id']).values()[0]
              data['name']=userDetails['name']
        data_list = list(hospital_list)

        return Response({"data": data_list}, status=status.HTTP_200_OK)

class getChemists(APIView):

    def get(self, request):
        chemist_list = Chemists.objects.all().values()
        for data in chemist_list:
              userDetails = User.objects.filter(id=data['user_id_id']).values()[0]
              data['name']=userDetails['name']
        data_list = list(chemist_list)
        return Response({"data": data_list}, status=status.HTTP_200_OK)


class getLabs(APIView):

    def get(self, request):
        labs_list = Lab_centers.objects.all().values()
        data_list = list(labs_list)
        return Response({"data": data_list}, status=status.HTTP_200_OK)



class HandleLoginStatus(APIView):

    def post(self, request):
        data = request.data.get('data')  # Use request.data to get data from the request body
        print(data)
        return Response({'data': data}, status=status.HTTP_200_OK)
    

class getDoctorDetails(APIView):

      def get(self, request, pk):
            data = Doctors.objects.filter(id=pk).values()[0]
            userData = User.objects.filter(id=data['user_id_id']).values()[0]
            print(userData)
            data['name']= userData['name']
            data['email']= userData['email']
            data['age']= userData['age']
            data['address']= userData['address']
            data['gender']= userData['gender']
            data['phone_number']= userData['phone_number']
            return Response({"data": data}, status=status.HTTP_200_OK)


class getHospitalDetails(APIView):

      def get(self, request, pk):
            data = Hospital.objects.filter(id=pk).values()[0]
            userData = User.objects.filter(id=data['user_id_id']).values()[0]
            data['email']= userData['email']
            data['phone_number']= userData['phone_number']
            return Response({"data": data}, status=status.HTTP_200_OK)
      


class getAgentDetails(APIView):

      def get(self, request, pk):
            userData = User.objects.filter(id=pk).values()[0]
            print(userData)
            return Response({"data": userData}, status=status.HTTP_200_OK)


class getChemistDetails(APIView):
      def get(self, request, pk):
            data = Chemists.objects.filter(id=pk).values("user_id_id__name", "user_id_id__email", "user_id_id__phone_number", "store_address")[0]
            return Response({"data": data}, status=status.HTTP_200_OK)