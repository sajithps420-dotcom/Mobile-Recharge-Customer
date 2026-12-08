from django.test import TestCase
from django.urls import reverse
from .models import Customer

class CustomerTests(TestCase):
    def setUp(self):
        self.data = {'name': 'Test Customer', 'mobile_number': '0123456789', 'operator': 'Jio', 'plan': '299 / 28 days'}
        self.customer = Customer.objects.create(**self.data)

    def test_home(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'Mobile Recharge Customer Record System')
        self.assertContains(response, 'Add Customer')

    def test_create(self):
        response = self.client.post(reverse('add_customer'), {**self.data, 'name': 'New Customer'})
        self.assertRedirects(response, reverse('customer_list'))
        self.assertTrue(Customer.objects.filter(name='New Customer').exists())

    def test_empty_field_rejected(self):
        for field in self.data:
            response = self.client.post(reverse('add_customer'), {**self.data, field: ' '})
            self.assertEqual(response.status_code, 200)
            self.assertEqual(Customer.objects.count(), 1)

    def test_list(self):
        response = self.client.get(reverse('customer_list'))
        for value in self.data.values():
            self.assertContains(response, value)

    def test_edit_prefilled(self):
        response = self.client.get(reverse('edit_customer', args=[self.customer.pk]))
        self.assertEqual(response.context['form'].initial['name'], self.data['name'])

    def test_update(self):
        response = self.client.post(reverse('edit_customer', args=[self.customer.pk]), {**self.data, 'plan': '499'})
        self.assertRedirects(response, reverse('customer_list'))
        self.customer.refresh_from_db()
        self.assertEqual(self.customer.plan, '499')

    def test_delete_confirmation_and_post(self):
        url = reverse('delete_customer', args=[self.customer.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertTrue(Customer.objects.filter(pk=self.customer.pk).exists())
        self.assertRedirects(self.client.post(url), reverse('customer_list'))
        self.assertFalse(Customer.objects.filter(pk=self.customer.pk).exists())

    def test_missing_customer(self):
        self.assertEqual(self.client.get(reverse('edit_customer', args=[99999])).status_code, 404)
