from django.shortcuts import render,redirect
from .models import Job

def home(request):
    query = request.GET.get('q', '')
    jobs = Job.objects.all()
    if query:
        jobs = jobs.filter(position__icontains=query)
    return render(request, 'home.html', {'jobs': jobs, 'query': query})
def vanta_lista(request):
    jobs = Job.objects.filter(status='vanta').order_by('-date_applied')
    return render(request, 'vanta_lista.html', {'jobs': jobs})
def lagg_till(request):
    if request.method == 'POST':
        company = request.POST.get('company')
        position = request.POST.get('position')
        status = request.POST.get('status')
        Job.objects.create(company=company, position=position, status=status)
        if status == 'vanta':
            return redirect('vanta_lista')
        return redirect('home')
    return render(request, 'jobs/lagg_till.html')       
    def about(request):    return render(request, 'about.html')
    return render(request, 'about.html')