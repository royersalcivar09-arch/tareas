from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Incident

@login_required(login_url='/accounts/login/')
def home(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        
        if title and description:
            Incident.objects.create(title=title, description=description)
            return redirect('home')
            
    incidents = Incident.objects.all()
    return render(request, 'incidents/home.html', {'incidents': incidents})
