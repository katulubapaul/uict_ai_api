from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer, LoginSerializer
import os

# Gemini AI SDK
import google.generativeai as genai
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


class RegisterView(APIView):
    """
    Registers a new user.
    """
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Account created successfully"})
        return Response(serializer.errors, status=400)


class LoginView(APIView):
    """
    Logs in a user and returns JWT tokens.
    """
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            refresh = RefreshToken.for_user(user)
            return Response({
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "email": user.email,
                "school_name": user.school_name
            })
        return Response(serializer.errors, status=400)


class ChatView(APIView):
    """
    Chat with Gemini AI.
    Works for both guests and authenticated users.
    """
    # Optional: allow any user (guest) to chat
    permission_classes = []  # Remove authentication for testing

    def post(self, request):
        user_message = request.data.get("message", "")
        if not user_message:
            return Response({"error": "Message is required"}, status=400)

        try:
            # Load Gemini AI model
            model = genai.TextGenerationModel.from_pretrained("gemini-1.5-flash")
            
            # Generate response
            response = model.predict(user_message)
            
            return Response({"reply": response.text})
        except Exception as e:
            return Response({"error": str(e)}, status=500)