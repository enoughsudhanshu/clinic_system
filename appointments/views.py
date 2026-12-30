from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Appointment, UserProfile


# Helper: Logged-in user ka role nikalna (patient / doctor / admin)
def get_user_role(user):
    if hasattr(user, 'userprofile'):
        return user.userprofile.role
    if user.is_superuser:
        return 'admin'
    return 'patient'


# ---------------- AUTH VIEWS ----------------

# 1. SIGNUP: Naya user aur uska role (UserProfile) SQLite me save karna
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role', 'patient')

        if User.objects.filter(username=username).exists():
            return render(request, 'appointments/signup.html', {'error': 'Username already exists!'})

        # create_user() password ko hash karke save karta hai
        user = User.objects.create_user(username=username, password=password)
        UserProfile.objects.create(user=user, role=role)

        return redirect('login')

    return render(request, 'appointments/signup.html')


# 2. LOGIN: Username/password check karke session start karna
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('appointment_list')

        return render(request, 'appointments/login.html', {'error': 'Invalid username or password!'})

    return render(request, 'appointments/login.html')


# 3. LOGOUT: User ka session khatam karna
def logout_view(request):
    logout(request)
    return redirect('login')


# ---------------- CRUD + RBAC VIEWS ----------------

# 1. READ: Role ke hisaab se appointments dikhana
@login_required(login_url='login')
def appointment_list(request):
    role = get_user_role(request.user)

    if role == 'patient':
        # Patient ko sirf uski apni appointments dikhengi
        appointments = Appointment.objects.filter(user=request.user).order_by('appointment_date', 'appointment_time')
    else:
        # Doctor aur Admin ko saari appointments dikhengi
        appointments = Appointment.objects.all().order_by('appointment_date', 'appointment_time')

    return render(request, 'appointments/index.html', {'appointments': appointments, 'role': role})


# 2. CREATE: Nayi appointment book karna aur logged-in user se jodna
@login_required(login_url='login')
def appointment_create(request):
    role = get_user_role(request.user)

    if request.method == 'POST':
        patient_name = request.POST.get('patient_name')
        phone = request.POST.get('phone')
        doctor_name = request.POST.get('doctor_name')
        appointment_date = request.POST.get('appointment_date')
        appointment_time = request.POST.get('appointment_time')
        reason = request.POST.get('reason')

        # Patient khud status Confirm nahi kar sakta, uska default 'Pending' rahega
        if role == 'patient':
            status = 'Pending'
        else:
            status = request.POST.get('status', 'Pending')

        Appointment.objects.create(
            user=request.user,
            patient_name=patient_name,
            phone=phone,
            doctor_name=doctor_name,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            reason=reason,
            status=status,
        )
        return redirect('appointment_list')

    return render(request, 'appointments/form.html', {'role': role})


# 3. UPDATE: Appointment edit karna (RBAC check ke saath)
@login_required(login_url='login')
def appointment_update(request, id):
    role = get_user_role(request.user)
    appointment = get_object_or_404(Appointment, id=id)

    # RBAC: Patient kisi aur ki appointment edit nahi kar sakta
    if role == 'patient' and appointment.user != request.user:
        return redirect('appointment_list')

    if request.method == 'POST':
        appointment.patient_name = request.POST.get('patient_name')
        appointment.phone = request.POST.get('phone')
        appointment.doctor_name = request.POST.get('doctor_name')
        appointment.appointment_date = request.POST.get('appointment_date')
        appointment.appointment_time = request.POST.get('appointment_time')
        appointment.reason = request.POST.get('reason')

        # Sirf Doctor aur Admin hi status badal sakte hain
        if role != 'patient':
            appointment.status = request.POST.get('status')

        appointment.save()
        return redirect('appointment_list')

    return render(request, 'appointments/form.html', {'appointment': appointment, 'role': role})


# 4. DELETE: Sirf Admin hi appointment delete kar sakta hai
@login_required(login_url='login')
def appointment_delete(request, id):
    role = get_user_role(request.user)

    # RBAC: Non-admin delete nahi kar sakta
    if role != 'admin':
        return redirect('appointment_list')

    appointment = get_object_or_404(Appointment, id=id)
    if request.method == 'POST':
        appointment.delete()
    return redirect('appointment_list')
