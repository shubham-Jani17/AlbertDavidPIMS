from django.shortcuts import render


def index(request):
    highlights = [
        {
            "title": "Parenteral & Therapeutic Formulations",
            "text": "Sterile large-volume parenterals, injectables, and essential formulations trusted by hospitals and clinicians.",
            "url_name": "services:index",
            "link_label": "Explore Healthcare Services",
        },
        {
            "title": "Research & Quality Operations",
            "text": "Continuous formulation development, cGMP-compliant manufacturing, and rigorous batch quality assurance.",
            "url_name": "core:activities",
            "link_label": "View Company Activities",
        },
        {
            "title": "Direct Product & Trade Enquiries",
            "text": "Dedicated support for hospitals, healthcare providers, and authorized pharmaceutical distributors.",
            "url_name": "enquiries:index",
            "link_label": "Submit an Enquiry",
        },
    ]
    return render(request, "core/home.html", {"highlights": highlights})


def about(request):
    pillars = [
        {
            "title": "Our Heritage",
            "text": "Established with a commitment to accessible and dependable healthcare, AlbertDavid PIMS supports hospital and clinical care with quality pharmaceutical formulations.",
        },
        {
            "title": "Our Mission",
            "text": "To manufacture and deliver safe, effective, and affordable healthcare products while maintaining strict regulatory and cGMP standards.",
        },
        {
            "title": "Quality & Integrity",
            "text": "Every batch undergoes multi-stage analytical testing, stability monitoring, and pharmacovigilance oversight to protect patient safety.",
        },
    ]
    return render(request, "core/about.html", {"pillars": pillars})


def contact(request):
    contact_info = {
        "company_name": "AlbertDavid PIMS (Pharmaceutical Information & Management System)",
        "address": "15, Chittaranjan Avenue, Kolkata - 700072, West Bengal, India",
        "phone": "+91-33-2212-9500",
        "email": "info@albertdavidpims.example.com",
        "hours": "Monday to Saturday, 9:30 AM - 6:00 PM IST",
        "support_note": "For product availability, hospital supply, or distributor onboarding, please use our online enquiry form.",
    }
    return render(request, "core/contact.html", {"contact": contact_info})


def activities(request):
    items = [
        {
            "title": "Formulation Research & Development",
            "text": "Developing stable parenteral solutions, sterile injectables, and specialty formulations tailored to clinical needs.",
        },
        {
            "title": "cGMP Manufacturing & Quality Control",
            "text": "Operating automated sterile production lines backed by microbiology, analytical testing, and regulatory documentation.",
        },
        {
            "title": "Nationwide & Institutional Distribution",
            "text": "Partnering with regional stockists and hospital networks to ensure timely availability of critical medicines.",
        },
        {
            "title": "Medical Education & Pharmacovigilance",
            "text": "Supporting healthcare professionals with product information, safety updates, and post-marketing surveillance.",
        },
    ]
    return render(request, "core/activities.html", {"items": items})
