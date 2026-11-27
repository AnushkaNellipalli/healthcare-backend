from rest_framework.test import APITestCase


class HealthcareAPITests(APITestCase):
    def register_and_login(self, email="a@test.com", name="Alice", password="StrongPass#123"):
        r = self.client.post("/api/auth/register/", {"name": name, "email": email, "password": password}, format="json")
        self.assertEqual(r.status_code, 201, r.data)
        r = self.client.post("/api/auth/login/", {"email": email, "password": password}, format="json")
        self.assertEqual(r.status_code, 200, r.data)
        return r.data["access"]

    def auth(self, token):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

    # ---- auth ----
    def test_register_validation(self):
        r = self.client.post("/api/auth/register/", {"name": "x", "email": "bad", "password": "123"}, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertFalse(r.data["success"])

    def test_duplicate_email_and_bad_login(self):
        self.register_and_login()
        r = self.client.post("/api/auth/register/", {"name": "B", "email": "A@test.com", "password": "StrongPass#123"}, format="json")
        self.assertEqual(r.status_code, 400)
        r = self.client.post("/api/auth/login/", {"email": "a@test.com", "password": "wrong"}, format="json")
        self.assertEqual(r.status_code, 400)

    def test_endpoints_require_auth(self):
        for url in ("/api/patients/", "/api/doctors/", "/api/mappings/"):
            self.assertEqual(self.client.get(url).status_code, 401)

    # ---- full flow ----
    def test_full_flow_and_isolation(self):
        t1 = self.register_and_login("a@test.com")
        t2 = self.register_and_login("b@test.com", "Bob")

        self.auth(t1)
        p = self.client.post("/api/patients/", {"name": "John", "age": 30, "gender": "M"}, format="json")
        self.assertEqual(p.status_code, 201, p.data)
        pid = p.data["id"]
        d = self.client.post("/api/doctors/", {"name": "Meera", "specialization": "Cardiology", "email": "m@h.com", "experience_years": 10}, format="json")
        self.assertEqual(d.status_code, 201, d.data)
        did = d.data["id"]

        self.assertEqual(len(self.client.get("/api/patients/").data), 1)
        self.assertEqual(self.client.put(f"/api/patients/{pid}/", {"name": "John D", "age": 31, "gender": "M"}, format="json").status_code, 200)
        self.assertEqual(self.client.post("/api/patients/", {"name": "", "age": 999, "gender": "X"}, format="json").status_code, 400)

        m = self.client.post("/api/mappings/", {"patient": pid, "doctor": did}, format="json")
        self.assertEqual(m.status_code, 201, m.data)
        mid = m.data["id"]
        self.assertEqual(self.client.post("/api/mappings/", {"patient": pid, "doctor": did}, format="json").status_code, 400)  # duplicate
        self.assertEqual(len(self.client.get("/api/mappings/").data), 1)
        g = self.client.get(f"/api/mappings/{pid}/")
        self.assertEqual(g.status_code, 200)
        self.assertEqual(g.data["doctors"][0]["doctor"]["name"], "Meera")

        # user 2: can see doctors, cannot see/modify user 1's patients or doctors
        self.auth(t2)
        self.assertEqual(len(self.client.get("/api/doctors/").data), 1)
        self.assertEqual(len(self.client.get("/api/patients/").data), 0)
        self.assertEqual(self.client.get(f"/api/patients/{pid}/").status_code, 404)
        self.assertEqual(self.client.delete(f"/api/patients/{pid}/").status_code, 404)
        self.assertEqual(self.client.put(f"/api/doctors/{did}/", {"name": "Hack", "specialization": "x", "email": "m@h.com"}, format="json").status_code, 403)
        self.assertEqual(self.client.post("/api/mappings/", {"patient": pid, "doctor": did}, format="json").status_code, 400)
        self.assertEqual(self.client.delete(f"/api/mappings/{mid}/").status_code, 404)

        # user 1 cleanup
        self.auth(t1)
        self.assertEqual(self.client.delete(f"/api/mappings/{mid}/").status_code, 204)
        self.assertEqual(self.client.delete(f"/api/doctors/{did}/").status_code, 204)
        self.assertEqual(self.client.delete(f"/api/patients/{pid}/").status_code, 204)
        self.assertEqual(self.client.get(f"/api/patients/{pid}/").status_code, 404)
