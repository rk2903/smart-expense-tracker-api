import json
import urllib.request
import urllib.error

BASE = 'http://127.0.0.1:8001'

def request(method, path, data=None):
    url = BASE + path
    headers = {'Content-Type': 'application/json'}
    if data is not None:
        data = json.dumps(data).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as res:
            return res.getcode(), json.loads(res.read().decode())
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode()
            return e.code, json.loads(body) if body else None
        except Exception:
            return e.code, None
    except Exception as e:
        print('Request failed:', e)
        return None, None


def run_tests():
    # Clean file if exists by ensuring no expenses yet
    # 1) Add expense
    expense = {
        "id": 1,
        "title": "Lunch",
        "amount": 250.50,
        "category": "Food",
        "date": "2026-08-01"
    }
    code, body = request('POST', '/expenses', expense)
    print('POST /expenses', code, body)

    # 2) Get all
    code, body = request('GET', '/expenses')
    print('GET /expenses', code, body)

    # 3) Filter by category
    code, body = request('GET', '/expenses/category/Food')
    print('GET /expenses/category/Food', code, body)

    # 4) Total
    code, body = request('GET', '/expenses/total')
    print('GET /expenses/total', code, body)

    # 5) Total by category
    code, body = request('GET', '/expenses/total/Food')
    print('GET /expenses/total/Food', code, body)

    # 6) Delete
    code, body = request('DELETE', '/expenses/1')
    print('DELETE /expenses/1', code, body)

    # 7) Confirm delete
    code, body = request('GET', '/expenses')
    print('GET /expenses after delete', code, body)

if __name__ == '__main__':
    run_tests()
