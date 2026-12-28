from django.shortcuts import render


from django.http import JsonResponse


def test_api(request):
    return JsonResponse({
        "status": "success",
        "message": "Timora Backend Connected Successfully!",
        "project": "Timora E-Commerce",
        "technology": "Django REST Framework"
    })
