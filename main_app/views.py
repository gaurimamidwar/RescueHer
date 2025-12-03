from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .forms import ContactForm
from .models import contact
from django.contrib.auth.models import User
from .mail import send_email
from .location import lat, log, location, city, state


# Home page
def home(request):
    return render(request, 'main_app/home.html')


# Register user
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f"New Account Created Successfully: {username}")
            login(request, user)
            messages.info(request, f"Logged in as {username}")
            return redirect('main_app:home')
        else:
            for msg in form.error_messages:
                messages.error(request, f"{msg}: form.error_messages[msg]")
    else:
        form = UserCreationForm()
    return render(request, 'main_app/register.html', {'form': form})


# Logout
def logout_request(request):
    logout(request)
    messages.info(request, "Logged out successfully!")
    return redirect("main_app:home")


# Login
def login_request(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"Successfully logged in as {username} !")
                return redirect("main_app:home")
            else:
                messages.error(request, "Invalid username or password")
        else:
            messages.error(request, "Invalid username or password")
    else:
        form = AuthenticationForm()
    return render(request, "main_app/login.html", {'form': form})


# Emergency contacts page
def emergency_contact(request):
    if not request.user.is_authenticated:
        return redirect("main_app:login")
    contacts = contact.objects.filter(user=request.user)
    total_contacts = contacts.count()
    return render(request, 'main_app/emergency_contact.html', {
        'contacts': contacts, 
        'total_contacts': total_contacts, 
        'user': request.user
    })


# Create contact
def create_contact(request):
    if not request.user.is_authenticated:
        return redirect("main_app:login")
    inst = contact(user=request.user)
    form = ContactForm(instance=inst)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=inst)
        if form.is_valid():
            form.save()
            messages.info(request, "New contact created successfully!!")
            messages.info(request, "An email has been sent to your contact!!")
            return redirect('main_app:emergency_contact')
    return render(request, 'main_app/create_contact.html', {'form': form})


# Update contact
def update_contact(request, pk):
    curr_contact = contact.objects.get(id=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=curr_contact)
        if form.is_valid():
            form.save()
            messages.info(request, f"{curr_contact.name} updated successfully!!")
            return redirect('main_app:emergency_contact')
    else:
        form = ContactForm(instance=curr_contact)
    return render(request, 'main_app/create_contact.html', {'form': form})


# Delete contact
def delete_contact(request, pk):
    curr_contact = contact.objects.get(id=pk)
    if request.method == "POST":
        curr_contact.delete()
        messages.info(request, f"{curr_contact.name} deleted successfully!!")
        return redirect('main_app:emergency_contact')
    return render(request, 'main_app/delete_contact.html', {'item': curr_contact})


# Emergency alert (send emails)
def emergency(request):
    if not request.user.is_authenticated:
        return redirect("main_app:login")
    
    try:
        contacts = contact.objects.filter(user=request.user)
        name = request.user.username
        link = f"https://www.google.com/maps/place/{lat},{log}"  # Use HTTPS
        
        if not contacts:
            messages.warning(request, "No emergency contacts found.")
            return render(request, 'main_app/emergency.html')
        
        for c in contacts:
            try:
                send_email(name, c.email, link)
                messages.info(request, f"Email sent to {c.email}")
            except Exception as e:
                messages.error(request, f"Failed to send email to {c.email}: {str(e)}")
        
        return render(request, 'main_app/emergency.html')
    except Exception as e:
        messages.error(request, f"Emergency alert failed: {str(e)}")
        return render(request, 'main_app/emergency.html')

# Helpline numbers
def helpline_numbers(request):
    return render(request, 'main_app/helpline_numbers.html', {'title': 'helpline_numbers'})


# --- Missing views causing 404s ---

def developers(request):
    return render(request, 'main_app/developers.html')


def women_rights(request):
    return render(request, 'main_app/women_rights.html')


def women_laws(request):
    return render(request, 'main_app/women_laws.html')
