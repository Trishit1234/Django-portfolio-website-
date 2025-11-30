from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.mail import send_mail
from .models import Project, Skill
from .forms import ContactForm

def index(request):
    projects = Project.objects.order_by('-updated_at')[:3]
    skills = Skill.objects.all()
    return render(request, 'portfolio/index.html', {'projects': projects, 'skills': skills})

def project_list(request):
    projects = Project.objects.order_by('-updated_at')
    return render(request, 'portfolio/projects.html', {'projects': projects})

def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'portfolio/project_detail.html', {'project': project})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            # Save to admin inbox via email and flash message
            send_mail(
                subject=f"Portfolio Contact from {cd['name']}",
                message=cd['message'],
                from_email=cd['email'],
                recipient_list=['owner@example.com'],
                fail_silently=True,
            )
            messages.success(request, "Thanks! Your message has been sent.")
            return redirect('portfolio:contact')
    else:
        form = ContactForm()
    return render(request, 'portfolio/contact.html', {'form': form})
