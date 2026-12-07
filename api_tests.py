"""
Small, safe functional checks for Wolfram|Alpha Full Results API.
Set WOLFRAM_APP_ID in the environment before running.
This is not a load test. It sends only a few requests.
"""
import json
import os
import sys
import unittest
import requests

BASE_URL = "https://api.wolframalpha.com/v2/query"
APP_ID = os.getenv("WOLFRAM_APP_ID", "").strip()
TIMEOUT = 25

@unittest.skipUnless(APP_ID, "Set WOLFRAM_APP_ID to run API tests")
class WolframAlphaAPITests(unittest.TestCase):
    def request_api(self, query, appid=APP_ID):
        params = {"appid": appid, "input": query, "output": "json", "format": "plaintext"}
        return requests.get(BASE_URL, params=params, timeout=TIMEOUT)

    def test_01_basic_arithmetic(self):
        r = self.request_api("2+2")
        self.assertEqual(r.status_code, 200, r.text[:500])
        data = r.json()
        self.assertTrue(data.get("queryresult", {}).get("success"), json.dumps(data)[:800])

    def test_02_integral_query(self):
        r = self.request_api("integrate x^2 dx")
        self.assertEqual(r.status_code, 200, r.text[:500])
        data = r.json()
        self.assertTrue(data.get("queryresult", {}).get("success"), json.dumps(data)[:800])

    def test_03_graph_query(self):
        r = self.request_api("plot x^2 from -5 to 5")
        self.assertEqual(r.status_code, 200, r.text[:500])
        data = r.json()
        self.assertTrue(data.get("queryresult", {}).get("success"), json.dumps(data)[:800])

    def test_04_missing_appid_is_rejected(self):
        r = requests.get(
            BASE_URL,
            params={"input": "2+2", "output": "json"},
            timeout=TIMEOUT
        )
        # The exact error code/body can vary; assert that it is not a successful computation.
        successful = False
        if r.status_code == 200:
            try:
                successful = bool(r.json().get("queryresult", {}).get("success"))
            except ValueError:
                successful = False
        self.assertFalse(successful, f"Unexpected successful response: {r.text[:500]}")

    def test_05_invalid_appid_is_not_successful(self):
        r = self.request_api("2+2", appid="INVALID_APP_ID_FOR_TEST")
        successful = False
        if r.status_code == 200:
            try:
                successful = bool(r.json().get("queryresult", {}).get("success"))
            except ValueError:
                successful = False
        self.assertFalse(successful, f"Unexpected successful response: {r.text[:500]}")

if __name__ == "__main__":
    if not APP_ID:
        print("WOLFRAM_APP_ID is not set. API tests will be reported as skipped.")
    unittest.main(verbosity=2)
