import http from 'k6/http';
import { check, sleep } from 'k6';

export let options = {
  vus: 20,
  duration: '5m',
  thresholds: {
    http_req_duration: ['p(95)<800'],
    http_req_failed: ['rate<0.01'],
  },
};

export default function () {
  let loginRes = http.post('https://app/api/v1/auth/login', JSON.stringify({
    email: 'member@test.com',
    password: 'pwd'
  }), { headers: { 'Content-Type': 'application/json' } });

  check(loginRes, { 'login success': r => r.status === 200 });

  sleep(1);
}
