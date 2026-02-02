from django.http import HttpResponse
from django.shortcuts import render

#specifi url
def test(request):
    return HttpResponse("Hello")

# def AboutUs(request):
#     return HttpResponse("About")

def AboutUs(request):
    return render(request,"aboutus.html")

def contactUs(request):
    return render(request,"contactus.html")

def home(request):
    return render(request,"home.html")

def movies(request):
    return render(request,"movies.html")

def shows(request):
    return render(request,"shows.html")

def news(request):
    return render(request,"news.html")

def recipe(request):
    ingredients = ["tomato","maggie"]
    data = {"name":"maggie","time":2,"ingredient":ingredients}
    return render(request,"recipe.html",data)

def cricket(request):
    player1 = ["virat", "Mohammed Siraj", "Rajat Patidar", "Anuj Rawat","Faf du Plessis"]
    player2 = ["Jadeja", "Raina", "Ashwin", "Shami", "Iyer","msdhoni"]
    teams ={
            "team1Name": "Royal Challanger Banglore",
            "cap1": "Virat Kohli",
            "1player": player1 ,
            "rcbtrophy": 1,
        
           "team2Name": "Chennai Super Kings",
            "cap2": "MS Dhoni",
            "2player": player2 ,
            "csktrophy": 5
        }
    return render(request,"cricket.html",teams)