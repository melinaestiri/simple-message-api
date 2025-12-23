from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class MessageView(APIView):
    def post(self, request):
        message = request.data.get("message")

        if not message:
            return Response(
                {"error": "Message is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response({
            "received_message": message,
            "response": "Message received successfully"
        })
