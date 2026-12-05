from django.shortcuts import render

# Create your views here.


def quote_view(request):
    quote = "Success is the sum of smail efforts"
    return render(request, "quotes/quote.html", {'quote': quote}) 
