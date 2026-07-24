from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Technician
from django.http import JsonResponse
from django.db import connection


def login_page(request):
    return HttpResponse(
        """
        <form method="POST" action="/login/">
            <input name="username" placeholder="username"><br>
            <input name="password" type="password" placeholder="password"><br>
            <button type="submit">Log In</button>
        </form>
        """
    )


@csrf_exempt
def login_view(request):
    username = request.POST.get("username")
    password = request.POST.get("password")

    technician = Technician.objects.filter(username=username, password=password).first()
    
    if technician:
        return HttpResponse(f"Login successful for {technician.username} as {technician.role}.")
    return HttpResponse("Invalid username or password.")
    print("querry executed")


def search_parts(request):

    term = request.GET.get('name')

    query = "SELECT * FROM parts WHERE name LIKE '%" + term + "%'"

    with connection.cursor() as cursor:
        cursor.execute(query)
        rows = cursor.fetchall()

    return JsonResponse(list(rows), safe=False)