import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 50 }, // Ramp up to 50 users over 30s
    { duration: '1m', target: 50 },  // Stay at 50 users for 1m
    { duration: '30s', target: 0 },  // Ramp down to 0 users over 30s
  ],
};

const BASE_URL = 'http://127.0.0.1:8000/api/v1';

export default function () {
  const res = http.get(`${BASE_URL}/health`);
  check(res, {
    'status is 200': (r) => r.status === 200,
  });
  
  const compRes = http.get(`${BASE_URL}/competitions/`);
  check(compRes, {
    'competitions returned 200': (r) => r.status === 200,
  });

  sleep(1);
}
