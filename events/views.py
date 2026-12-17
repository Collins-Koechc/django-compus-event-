from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q, F
from django.core.paginator import Paginator
from .models import Events, Category
from .forms import EVentsForm


@login_required
def event_list(request):
    events = Events.objects.all().order_by('-created_at')

    query = requet.GET.get('q')
    if query:
        events = events.filter(Q(title__icontains=query) | Q(venue__icontains=query))
    
    tag_name = request.GET.get('tag')
    if tag_name:
        events = events.filter(tags__name=tag_nmae)
    

        paginator = Paginator(events, 7)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)


    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()
            form.save_m2m()
            messages.success(request,f"Published {event.title}!")


            to be contied..........    