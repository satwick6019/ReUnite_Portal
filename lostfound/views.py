from django.shortcuts import render, redirect
from .forms import LostItemForm, FoundItemForm
from .models import LostItem, FoundItem

def home(request):
    return render(request, 'lostfound/home.html')

def report_lost_item(request):
    if request.method == 'POST':
        form = LostItemForm(request.POST, request.FILES)
        if form.is_valid():
            lost_item = form.save(commit=False)
            lost_item.user = request.user   # ✅ attach user
            lost_item.save()
            return redirect('home')
    else:
        form = LostItemForm()
    return render(request, 'lostfound/report_lost.html', {'form': form})

def report_found_item(request):
    if request.method == 'POST':
        form = FoundItemForm(request.POST, request.FILES)
        if form.is_valid():
            found_item = form.save(commit=False)
            found_item.user = request.user
            found_item.save()
        return redirect('home')
    else:
        form = FoundItemForm()
    return render(request, 'lostfound/report_found.html', {'form': form})

def lost_items_list(request):
    items = LostItem.objects.all().order_by('-created_at')   # newest first
    return render(request, 'lostfound/lost_items_list.html', {'items': items})

def found_items_list(request):
    items = FoundItem.objects.all()
    # .order_by('-created_at')
    return render(request, 'lostfound/found_items_list.html', {'items': items})

def claim_lost_item(request, item_id):
    item = get_object_or_404(LostItem, id=item_id)

    if item.status != "Claimed":
        # 1. Mark lost item as claimed
        item.status = "Claimed"
        item.save()

        # 2. Create FoundItem entry
        FoundItem.objects.create(
            title=item.title,
            description=item.description,
            photo=item.photo,    # only if LostItem has an ImageField
            user=request.user,   # who claimed it
            status="Found"       # or "Claimed", depending on your model
        )

        messages.success(request, f"Item '{item.title}' has been claimed and added to Found Items.")
    else:
        messages.warning(request, f"Item '{item.title}' is already claimed.")

    return redirect('lost_items')

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from .models import LostItem, FoundItem
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import LostItemForm
from .models import LostItem, FoundItem


@login_required
def student_dashboard(request):
    # 1. Handle form submission for lost item
    if request.method == "POST":
        form = LostItemForm(request.POST, request.FILES)
        if form.is_valid():
            lost_item = form.save(commit=False)
            lost_item.user = request.user
            lost_item.save()
            messages.success(request, "Lost item reported successfully!")
            return redirect("student_dashboard")
    else:
        form = LostItemForm()

    # 2. Fetch only THIS student's lost items
    my_lost_items = LostItem.objects.filter(user=request.user).order_by("-created_at")

    return render(request, "lostfound/dashboard.html", {
        "form": form,
        "my_lost_items": my_lost_items
    })


@login_required
def mark_item_found(request, item_id):
    item = get_object_or_404(LostItem, id=item_id, user=request.user)

    # Delete from LostItem
    item.delete()

    # If exists in FoundItem, delete that too
    FoundItem.objects.filter(title=item.title, description=item.description).delete()
    FoundItem.objects.filter(title=item.title, description=item.description).delete()
    messages.success(request, f"Item '{item.title}' marked as found and removed.")
    return redirect("student_dashboard")


from django.contrib.auth import authenticate, login, logout
from .forms import CustomSignupForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages


def signup_view(request):
    if request.method == "POST":
        form = CustomSignupForm(request.POST)   # ✅ use custom form
        if form.is_valid():
            form.save()
            messages.success(request, "Account created! Please log in.")
            return redirect('login')
    else:
        form = CustomSignupForm()  # ✅ use custom form
    return render(request, 'lostfound/signup.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'lostfound/login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('home')  # back to homepage


@login_required(login_url='login')
def dashboard(request):
    lost_items = LostItem.objects.filter(user=request.user)

    if request.method == "POST":
        # When form is submitted
        item_name = request.POST.get("item_name")
        description = request.POST.get("description")
        LostItem.objects.create(user=request.user, item_name=item_name, description=description)
        return redirect('report_lost')  # reload page

    return render(request, 'lostfound/dashboard.html', {'lost_items': lost_items})
@login_required
def delete_lost_item(request, item_id):
    item = get_object_or_404(LostItem, id=item_id, user=request.user)
    if request.method == "POST":
        item.delete()
        return redirect("student_dashboard") 
    


from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import LostItem, FoundItem

from django.core.mail import send_mail
from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import FoundItemForm
from .models import LostItem, FoundItem
from django.conf import settings


def report_found_item(request):
    if request.method == "POST":
        form = FoundItemForm(request.POST, request.FILES)
        if form.is_valid():
            found_item = form.save(commit=False)
            # ❌ Do NOT assign request.user (finder is anonymous)
            found_item.save()

            # ✅ Match lost items by category
            lost_matches = LostItem.objects.filter(category__iexact=found_item.category)

            # ✅ Notify lost item owners (who are logged in users)
            for lost_item in lost_matches:
                if lost_item.user and lost_item.user.email:  # only if valid user exists
                    subject = f"Possible match for your lost item ({lost_item.category})"
                    message = (
                        f"Hi {lost_item.user.username},\n\n"
                        f"Someone has reported a found item that may match yours:\n\n"
                        f"Title: {found_item.title}\n"
                        f"Description: {found_item.description}\n"
                        f"Category: {found_item.category}\n"
                        f"Finder Name: {found_item.name_of_finder}\n"
                        f"Finder Email: {found_item.email}\n"
                        f"Finder Phone: {found_item.phone_number}\n\n"
                        f"Please contact the finder directly to claim your item."
                    )

                    send_mail(
                        subject,
                        message,
                        settings.DEFAULT_FROM_EMAIL,  # FROM (your host email)
                        [lost_item.user.email],       # TO (lost reporter)
                        fail_silently=False,
                    )

            messages.success(
                request,
                "Found item reported! Matching lost item owners have been notified by email."
            )
            return redirect("home")
    else:
        form = FoundItemForm()

    return render(request, "lostfound/report_found.html", {"form": form})



from django.core.mail import send_mail
from django.http import HttpResponse

def test_email(request):
    try:
        send_mail(
            'Test Email from ReUnite',
            'Hello! This is a test email to check if your email setup works.',
            'singhsatwick0@gmail.com',   # same as EMAIL_HOST_USER
            ['singhsatwick7@gmail.com'],  # replace with your email to receive test
            fail_silently=False,
        )
        return HttpResponse("✅ Test email sent successfully!")
    except Exception as e:
        return HttpResponse(f"❌ Error: {e}")