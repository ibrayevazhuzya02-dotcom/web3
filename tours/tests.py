from django.test import TestCase
from django.urls import reverse

class TourPagesTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Қазақстанды бірге аралайық")

    def test_tour_list_has_nine_items(self):
        response = self.client.get(reverse("tour_list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["tours"]), 9)
