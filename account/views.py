from django.shortcuts import render
from django.http import JsonResponse,HttpResponse
# from django.views.decorators.csrf import csrf_exempt

# # Create your views here.
# @csrf_exempt
# def register(request):
#     if request.method !='post':
#         return JsonResponse({"error":"wrong method"})
#     else:
#         return JsonResponse({"message":"user Created Successfully"})
#        })
#     return HttpResponse("<h1> he")
    
def register(request):
    return HttpResponse ("<h1> Hello,  register here </h1> ")