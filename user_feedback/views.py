
from django.shortcuts import render
from .models import Feedback

def feedback_list(request):
    feedbacks=Feedback.objects.filter(is_approved=True)
    return render(request,'user_feedback/feedback_list.html',{'feedbacks':feedbacks})