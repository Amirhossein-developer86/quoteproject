from django.shortcuts import render

# Create your views here.


def quote_view(request):
    quote = "Success is the sum of small efforts"
    return render(request, "quotes/quote.html", {'quote': quote}) 


def quotes_list_view(request):
    quotes = [
        "Success is the sum of small efforts",
        "Believe you can and you're halfway there.",
        "The secret of getting ahead is getting started.",
    ]
    return render(request, "quotes/quotes_list.html", {"quotes": quotes})