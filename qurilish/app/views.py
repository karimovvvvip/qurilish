from django.shortcuts import render, get_object_or_404
from .models import Company, Building

def home(request):
    companies = Company.objects.all()
    buildings = Building.objects.all()
    return render(request, 'home.html', {
        'companies': companies,
        'buildings': buildings
    })


def company_page(request, id):
    company = get_object_or_404(Company, id=id)
    buildings = Building.objects.filter(company=company)
    return render(request, 'company.html', {
        'company': company,
        'buildings': buildings
    })


def building_page(request, id):
    building = get_object_or_404(Building, id=id)
    return render(request, 'building.html', {
        'building': building
    })


