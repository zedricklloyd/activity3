from django.shortcuts import render, redirect
from .models import Profile

def profile_page(request):
    profile, created = Profile.objects.get_or_create(id=1)

    if request.method == "POST":
        if request.FILES.get("profile_picture"):
            profile.profile_picture = request.FILES["profile_picture"]
            profile.save()

        return redirect("profile")

    return render(request, "profile/profile.html", {
        "profile": profile
    })