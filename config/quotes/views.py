from django.shortcuts import render

# Create your views here.


def quote_view(request):
    quote = "Success is the sum of smail efforts repeated day in and day out."
    return render(request, "quotes/quote.html") 
