from django.shortcuts import render


def index(request):
    items = [
        {
            "title": "Sterile Parenteral & IV Solutions",
            "text": "High-purity large-volume and small-volume parenterals formulated for hospital, surgical, and critical-care settings.",
        },
        {
            "title": "Contract Manufacturing & Formulation Support",
            "text": "End-to-end sterile manufacturing, aseptic filling, and packaging capabilities aligned with national and international GMP norms.",
        },
        {
            "title": "Quality Assurance & Regulatory Compliance",
            "text": "Comprehensive stability studies, batch release testing, and documentation support for institutional and export buyers.",
        },
        {
            "title": "Hospital Supply & Cold-Chain Logistics",
            "text": "Reliable dispatch and temperature-monitored distribution to hospitals, clinics, and authorized pharmaceutical distributors.",
        },
        {
            "title": "Medical Information & Pharmacovigilance",
            "text": "Dedicated clinical information desk handling dosage queries, safety reporting, and healthcare practitioner enquiries.",
        },
    ]
    return render(request, "services/index.html", {"items": items})
