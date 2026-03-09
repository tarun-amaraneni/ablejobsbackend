from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from ajapp.models import Employer, Employee
from rest_framework_simplejwt.tokens import UntypedToken
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.tokens import AccessToken

class CustomJWTAuthentication(BaseAuthentication):

    def authenticate(self, request):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return None  # No token provided, skip authentication

        try:
            # Extract the token from the 'Authorization' header
            token = auth_header.split(' ')[1]

            # Decode the JWT token using AccessToken
            access_token = AccessToken(token)  # This validates the token and decodes it

            user_type = access_token.get('user_type')
            user_id = access_token.get('user_id')  # Getting the user_id (user.code)
            
            print(user_type)
            print(user_id)

            if not user_type or not user_id:
                raise AuthenticationFailed("User type or ID not found in the token.")
            
            # Based on user_type (Employee, Employer, etc.), validate and fetch the user
            if user_type == 'Employer':
                user = Employer.objects.filter(code=user_id).first()  # Use `user_id` (which is `user.code`) here
            elif user_type == 'Employee':
                user = Employee.objects.filter(code=user_id).first()  # Use `user_id` (which is `user.code`) here

            if not user:
                raise AuthenticationFailed("User not found.")
            
            # Return the user object and the token
            return (user, token)

        except Exception as e:
            raise AuthenticationFailed(f"Error authenticating user: {str(e)}")
