from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Listing
from .forms import ListingForm


def home(request):
    listings = Listing.objects.all()

    return render(request, 'home.html', {
        'listings': listings
    })


def listing_detail(request, id):
    listing = get_object_or_404(Listing, id=id)

    return render(request, 'listing_detail.html', {
        'listing': listing
    })


@login_required
def new_listing(request):

    if request.method == 'POST':

        form = ListingForm(request.POST)

        if form.is_valid():

            listing = form.save(commit=False)

            listing.user = request.user

            listing.save()

            return redirect('/')

    else:
        form = ListingForm()

    return render(request, 'new_listing.html', {
        'form': form
    })