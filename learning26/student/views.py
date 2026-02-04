from django.shortcuts import render

def studentList(request):
    student = [
        {"name":"Aayush","age":22,"city":"Ahmedabad"},
        {"name":"Bhavesh","age":22,"city":"surendranagar"},
        {"name":"Dhruv","age":21,"city":"Rajkot"},
        {"name":"Esha","age":22,"city":"surat"},
        {"name":"Riya","age":21,"city":"Ahmedabad"},
    ]
    return render(request,"student/list.html",{"students":student})
    