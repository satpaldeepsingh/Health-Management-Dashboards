from django.urls import path
from mainapp import eres_views
from mainapp import views
from .views import *
from django.conf import settings


app_name='eres'
urlpatterns = [
      
# ---------------------------------New URLS---------------------------------------------
      
    #   ? and===================MAIN PAGE --------------------------------
      
    # path("main/", views.MainIndexPage, name="main"),
    path('login',views.HandleLogin,name="login"),
    # path('status', views.HandleLogoutStatus,name="status"),

      

    # '''SUPER ADMIN URLS --------------------------------'''
      

    path('super-admin/dashboard/',views.superAdminLogin,name="super-admin"),
    path('super-admin/doctor-list',views.approve_doctor_list,name="doctor-list"),
    path('super-admin/doctor-list-request',views.disapprove_doctor_list,name="doctor-list-request"),
    path('super-admin/hospital-list',views.approve_hospital_list,name="hospital-list"),
    path('super-admin/hospital-list-request',views.disapprove_hospital_list,name="hospital-list-request"),
    path('super-admin/speciality-list',views.speciality_List,name="speciality-list"),
    path('super-admin/add-speciality',views.add_speciality,name="add-speciality"),
    path('super-admin/add-banner',views.add_banner,name="add-banner"),
    path('super-admin/banner-list',views.banner_List,name="banner-list"),
    path('super-admin/add-hospital',views.Admin_HospitalOnboard,name="add-hospital"),
    path('super-admin/add-doctors',views.Admin_DoctorOnboard,name="add-doctors"),
    path('super-admin/add-symptoms',views.Admin_addSymptoms,name="add-symptoms"),
    path('super-admin/symptoms-list',views.Admin_SymptomsList,name="symptoms-list"),
    path('super-admin/add-lab',views.Admin_AddLab,name="add-lab"),
    path('super-admin/category-for-lab-test',views.Admin_CategoryLabtest,name="category-for-lab-test"),
    path('super-admin/create-lab-test',views.Admin_createlabtest,name="create-lab-test"),
    path('super-admin/test-for-lab',views.Admin_testforLab,name="test-for-lab"),
    path('super-admin/patient-appointment',views.Admin_patientAppointMentSlot,name="patient-appointment"),
    path('super-admin/labs',views.LabList,name="labs"),
    path('super-admin/appointments/',views.All_Appointments,name="appointments"),
    path('super-admin/appointment-details/<int:pk>',views.AppointMentDetails,name="appointment-details"),
    path('super-admin/chemists',views.Chemist_labs,name="chemists"),
    path('super-admin/add-chemist/',views.AddChemist,name="add-chemist"),
    path('super-admin/patients/',views.AllPatients,name="patients"),
    path('super-admin/agents/',views.AgentsList,name="agents"),
    path('super-admin/add-agent/',views.AddAgent,name="add-agent"),
    path('super-admin/doctor-profile/<int:pk>',views.DoctorProfiles,name="doctor-profile"),










    # '''AGENT URLS --------------------------------'''


    path('agent/agent-dashboard/',views.AgentOnBoardDashBoard,name="agent-dashboard"),
    path("agent/hospital-onboarding", views.HospitalOnboard, name="hospital-onboarding"),
    path("agent/doctor-onboarding", views.DoctorOnboard, name="doctor-onboarding"),








    # '''DOCTOR DASHBOARD  URLS --------------------------------'''

    path('doctor/doctor-dashboard/',views.DoctorLogin,name="doctor-dashboard"),
    path('doctor/patients-list/',views.PatientList,name="patients-list"),
    path('doctor/appointments-list/',views.AppointmentList,name="appointments-list"),
    path('doctor/patients-details/<int:pk>',views.patientsDetails,name="patients-details"),
    path('doctor/appointments-details/<int:pk>',views.AppointmentDetailsView,name="appointments-details"),
    path('doctor/app-calender/',views.app_calender,name="app-calender"),











    # '''Hospital DASHBOARD  URLS --------------------------------'''

    path('hospital/hospital-dashboard/',views.HospitalDashboard,name="hospital-dashboard"),
    path('hospital/add-doctor/',views.AddDoctorToHospital,name="add-doctor"),
    path('hospital/hospital-doctors/',views.HospitalDoctorsList,name="hospital-doctors"),
    path('hospital/appointments-details/',views.AppointmentDetails,name="appointments-details"),



    # '''LABS DASHBOARD  URLS --------------------------------'''


    path("labs/labs-dashboard/",views.LabsDashboard,name="labs-dashboard"),



    # '''CHEMIST DASHBOARD  URLS --------------------------------'''

    path("chemist/chemist-dashboard/",views.ChemistDashboard,name="chemist-dashboard"),






    # '''Hospital DASHBOARD  URLS --------------------------------'''

################################ API's URLS -------------------------------->

    path('super-admin/doctors-list', GetDoctors.as_view(),name="doctors-list"),
    path('super-admin/hospitals-list', getHospitals.as_view(),name="hospitals-list"),
    path('super-admin/chemists-list', getChemists.as_view(),name="chemists-list"),
    path('super-admin/labs-list', getLabs.as_view(),name="labs-list"),
    path('super-admin/doctor-data/<int:pk>', getDoctorDetails.as_view(),name="doctor-data"),
    path('super-admin/hospital-data/<int:pk>', getHospitalDetails.as_view(),name="hospital-data"),
    path('super-admin/agent-data/<int:pk>', getAgentDetails.as_view(),name="agent-data"),
    path('super-admin/chemist-data/<int:pk>', getChemistDetails.as_view(),name="chemist-data"),
    

# -------------------------------BAD REQUEST----------------------------------------


    path('error/page-error-500/',eres_views.page_error_500,name="page-error-500"),


# -----------------------------------------------------------------------


    path('index/',eres_views.index,name="index"),
    path('index-2/',eres_views.index_2,name="index-2"),
    path('patient-list',eres_views.patient_list,name="patient-list"),
    path('patient-details',eres_views.patient_details,name="patient-details"),
    path('doctor-lists',eres_views.doctor_list,name="doctor-lists"),
    path('doctor-details',eres_views.doctor_details,name="doctor-details"),
    path('reviews',eres_views.reviews,name="reviews"),
    path('appointment',eres_views.appointment,name="appointment"),
    path('staff',eres_views.staff,name="staff"),
    path('staff-profile',eres_views.staff_profile,name="staff-profile"),

    path('app-profile/',eres_views.app_profile,name="app-profile"),
    path('edit-profile/',eres_views.edit_profile,name="edit-profile"),
    path('post-details/',eres_views.post_details,name="post-details"),
    path('email-compose/',eres_views.email_compose,name="email-compose"),
    path('email-inbox/',eres_views.email_inbox,name="email-inbox"),
    path('email-read/',eres_views.email_read,name="email-read"),
    path('ecom-product-grid/',eres_views.ecom_product_grid,name="ecom-product-grid"),
    path('ecom-product-list/',eres_views.ecom_product_list,name="ecom-product-list"),
    path('ecom-product-detail/',eres_views.ecom_product_detail,name="ecom-product-detail"),
    path('ecom-product-order/',eres_views.ecom_product_order,name="ecom-product-order"),
    path('ecom-checkout/',eres_views.ecom_checkout,name="ecom-checkout"),
    path('ecom-invoice/',eres_views.ecom_invoice,name="ecom-invoice"),
    path('ecom-customers/',eres_views.ecom_customers,name="ecom-customers"),
    path('chart-flot/',eres_views.chart_flot,name="chart-flot"),
    path('chart-morris/',eres_views.chart_morris,name="chart-morris"),
    path('chart-chartjs/',eres_views.chart_chartjs,name="chart-chartjs"),
    path('chart-chartist/',eres_views.chart_chartist,name="chart-chartist"),
    path('chart-sparkline/',eres_views.chart_sparkline,name="chart-sparkline"),
    path('chart-peity/',eres_views.chart_peity,name="chart-peity"),

    path('ui-accordion/',eres_views.ui_accordion,name="ui-accordion"),
    path('ui-alert/',eres_views.ui_alert,name="ui-alert"),
    path('ui-badge/',eres_views.ui_badge,name="ui-badge"),
    path('ui-button/',eres_views.ui_button,name="ui-button"),
    path('ui-modal/',eres_views.ui_modal,name="ui-modal"),
    path('ui-button-group/',eres_views.ui_button_group,name="ui-button-group"),
    path('ui-list-group/',eres_views.ui_list_group,name="ui-list-group"),
    path('ui-media-object/',eres_views.ui_media_object,name="ui-media-object"),
    path('ui-card/',eres_views.ui_card,name="ui-card"),
    path('ui-carousel/',eres_views.ui_carousel,name="ui-carousel"),
    path('ui-dropdown/',eres_views.ui_dropdown,name="ui-dropdown"),
    path('ui-popover/',eres_views.ui_popover,name="ui-popover"),
    path('ui-progressbar/',eres_views.ui_progressbar,name="ui-progressbar"),
    path('ui-tab/',eres_views.ui_tab,name="ui-tab"),
    path('ui-typography/',eres_views.ui_typography,name="ui-typography"),
    path('ui-pagination/',eres_views.ui_pagination,name="ui-pagination"),
    path('ui-grid/',eres_views.ui_grid,name="ui-grid"),
    

    path('uc-select2/',eres_views.uc_select2,name="uc-select2"),
    path('uc-nestable/',eres_views.uc_nestable,name="uc-nestable"),
    path('uc-noui-slider/',eres_views.uc_noui_slider,name="uc-noui-slider"),
    path('uc-sweetalert/',eres_views.uc_sweetalert,name="uc-sweetalert"),
    path('uc-toastr/',eres_views.uc_toastr,name="uc-toastr"),
    path('map-jqvmap/',eres_views.map_jqvmap,name="map-jqvmap"),
    path('uc-lightgallery/',eres_views.uc_lightgallery,name="uc-lightgallery"),

    path('widget-basic/',eres_views.widget_basic,name="widget-basic"),

    path('form-element/',eres_views.form_element,name="form-element"),
    path('form-wizard/',eres_views.form_wizard,name="form-wizard"),
    path('form-editor/',eres_views.form_editor,name="form-editor"),
    path('form-pickers/',eres_views.form_pickers,name="form-pickers"),
    path('form-validation/',eres_views.form_validation,name="form-validation"),

    path('table-bootstrap-basic/',eres_views.table_bootstrap_basic,name="table-bootstrap-basic"),
    path('table-datatable-basic/',eres_views.table_datatable_basic,name="table-datatable-basic"),


    path('page-login/',eres_views.page_login,name="page-login"),
    path('page-register/',eres_views.page_register,name="page-register"),
    path('page-forgot-password/',eres_views.page_forgot_password,name="page-forgot-password"),
    path('page-lock-screen/',eres_views.page_lock_screen,name="page-lock-screen"),
    path('page-empty/',eres_views.page_empty,name="page-empty"),
    path('page-error-400/',eres_views.page_error_400,name="page-error-400"),
    path('page-error-403/',eres_views.page_error_403,name="page-error-403"),
    path('page-error-404/',eres_views.page_error_404,name="page-error-404"),
    path('page-error-503/',eres_views.page_error_503,name="page-error-503"),

]