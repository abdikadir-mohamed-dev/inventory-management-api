import unittest
from app import app

class FlaskTest(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_get_inventory(self):
        response = self.client.get("/inventory")
        self.assertEqual(response.status_code, 200)

    def test_get_item(self):
        response = self.client.get("/inventory/1")
        self.assertEqual(response.status_code, 200)

    def test_add_item(self):
        response = self.client.post("/inventory", json={
            "product_name":"Juice",
            "brand":"Minute Maid",
            "price":5,
            "stock":10
        })

        self.assertEqual(response.status_code,201)

    def test_update_item(self):
        response = self.client.patch("/inventory/1", json={
            "price":10
        })

        self.assertEqual(response.status_code,200)

    def test_delete_item(self):
        response = self.client.delete("/inventory/2")
        self.assertEqual(response.status_code,200)

if __name__=="__main__":
    unittest.main()