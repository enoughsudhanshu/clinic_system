from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Appointment, UserProfile


class AppointmentAuthRBACTests(TestCase):
    def test_auth_and_rbac_flow(self):
        # 1. Anonymous user is redirected to login
        res = self.client.get(reverse('appointment_list'))
        self.assertEqual(res.status_code, 302)
        self.assertIn(reverse('login'), res.url)

        # 2. Signup 3 users: patient1, patient2, doctor1, admin1
        self.client.post(reverse('signup'), {'username': 'patient1', 'password': '123', 'role': 'patient'})
        self.client.post(reverse('signup'), {'username': 'patient2', 'password': '123', 'role': 'patient'})
        self.client.post(reverse('signup'), {'username': 'doctor1', 'password': '123', 'role': 'doctor'})
        self.client.post(reverse('signup'), {'username': 'admin1', 'password': '123', 'role': 'admin'})

        self.assertEqual(User.objects.count(), 4)
        self.assertEqual(UserProfile.objects.get(user__username='doctor1').role, 'doctor')

        # 3. patient1 logs in and books appointment
        self.client.login(username='patient1', password='123')
        self.client.post(reverse('appointment_create'), {
            'patient_name': 'Rahul',
            'phone': '9999999999',
            'doctor_name': 'Dr. Sharma (General)',
            'appointment_date': '2026-12-31',
            'appointment_time': '10:30',
            'reason': 'Fever',
            'status': 'Confirmed',  # Should be ignored for patient -> stays Pending
        })
        appt = Appointment.objects.first()
        self.assertEqual(appt.status, 'Pending')

        # 4. patient2 logs in -> should NOT see patient1's appointment, and cannot delete
        self.client.login(username='patient2', password='123')
        res = self.client.get(reverse('appointment_list'))
        self.assertNotContains(res, 'Rahul')
        self.client.post(reverse('appointment_delete', args=[appt.id]))
        self.assertEqual(Appointment.objects.count(), 1)

        # 5. doctor1 logs in -> sees all appointments and can update status, but cannot delete
        self.client.login(username='doctor1', password='123')
        res = self.client.get(reverse('appointment_list'))
        self.assertContains(res, 'Rahul')
        self.client.post(reverse('appointment_update', args=[appt.id]), {
            'patient_name': 'Rahul',
            'phone': '9999999999',
            'doctor_name': 'Dr. Sharma (General)',
            'appointment_date': '2026-12-31',
            'appointment_time': '10:30',
            'reason': 'Fever',
            'status': 'Confirmed',
        })
        appt.refresh_from_db()
        self.assertEqual(appt.status, 'Confirmed')
        self.client.post(reverse('appointment_delete', args=[appt.id]))
        self.assertEqual(Appointment.objects.count(), 1)

        # 6. admin1 logs in -> can delete
        self.client.login(username='admin1', password='123')
        self.client.post(reverse('appointment_delete', args=[appt.id]))
        self.assertEqual(Appointment.objects.count(), 0)
