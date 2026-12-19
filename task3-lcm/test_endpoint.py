"""HTTP smoke tests. Usage: python3 test_endpoint.py https://YOUR-SERVICE.onrender.com"""
import sys
import urllib.request

base = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://localhost:5000"
endpoint = base + "/heghineh_aghajanyan_gmail_com"

cases = [
    ("x=12&y=18", "36"),
    ("x=7&y=11", "77"),
    ("x=21&y=21", "21"),
    ("x=5&y=1", "5"),
    ("x=0006&y=0008", "24"),
    ("x=9223372036854775808&y=3", "27670116110564327424"),
    ("x=0&y=5", "NaN"),
    ("x=3&y=0", "NaN"),
    ("x=-2&y=8", "NaN"),
    ("x=2.5&y=8", "NaN"),
    ("x=8&y=abc", "NaN"),
    ("x=5", "NaN"),
    ("x=&y=7", "NaN"),
    ("x=5&x=6&y=7", "NaN"),
    ("x=%2B4&y=5", "NaN"),
    ("x=%204&y=5", "NaN"),
    ("x=1e3&y=5", "NaN"),
    ("x=%D9%A2&y=5", "NaN"),
]

for query, expected in cases:
    with urllib.request.urlopen(endpoint + "?" + query, timeout=90) as response:
        body = response.read().decode("utf-8")
        assert response.status == 200, response.status
        assert response.headers.get_content_type() == "text/plain", response.headers
        assert body == expected, (query, expected, body)
        print(f"PASS {query}: {body}")
print(f"{len(cases)} HTTP checks passed.")
