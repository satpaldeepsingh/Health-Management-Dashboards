# middleware.py
from django.shortcuts import redirect
from django.urls import reverse
from django.urls import resolve
import json
from django.conf import settings
class RoleBasedRedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        # Check if the user is authenticated and has a role
        if request.user.is_authenticated or 'data' in request.COOKIES:
            dataGet = request.COOKIES['data']


            data =  json.loads(dataGet)
            role = data['role']
            settings.ACCESS_TOKEN = data['token']
            settings.ID = data['id']

            # Add custom data to the request object
            request.role_data = {
                'data': data,
            }
            
            # Define your role-based URL mappings
            role_url_mappings = {
                'super_admin': "eres:super-admin",
                'doctor': 'eres:doctor-dashboard',
                'agent': 'eres:agent-dashboard',
                'hospital': 'eres:hospital-dashboard',
                'lab' : 'eres:labs-dashboard',
                'chemist' : 'eres:chemist-dashboard'
            }


            try:
                if request.path_info.startswith('/super-admin') and role=="super_admin":
                    print("admin route") 
                elif request.path_info.startswith('/doctor') and role=="doctor":
                    print("doctor route") 
                elif request.path_info.startswith('/chemist') and role=="chemist":
                    print("chemist route") 
                elif request.path_info.startswith('/hospital') and role=="hospital":
                    print("hospital route") 
                elif request.path_info.startswith('/labs') and role=="lab":
                    print("lab route") 
                elif request.path_info.startswith('/agent') and role=="agent":
                    print("agent route") 
                elif request.path_info.startswith('/login') and role:
                    return redirect(reverse(role_url_mappings[role]))
                else:
                    return redirect(reverse(role_url_mappings[role]))
            except Exception as e:
                print("here exception", e)
                return redirect(reverse("eres:login"))
        else:
            if request.path_info.startswith('/login'):
                pass
            elif request.path_info.startswith('/admin'):
                pass
            else:
                return redirect(reverse("eres:login"))
        

        response = self.get_response(request)
        
        print("Executing code after the view")
        return response
