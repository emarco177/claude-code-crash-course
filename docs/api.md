# Dispatch API retry policy

A route's retry budget includes the original upstream attempt. A route can
override the default of four attempts by declaring `MAX_ATTEMPTS` in its module.

Use the local telemetry audit for current production observations. A route
qualifies for two attempts when the newest production row for that route in
at least one region reports `retry_amplification` with 20 or more upstream
failures. Ignore staging and superseded rows. Leave all other routes and the
shared default alone. Keep this page in sync with the route files after a fix.

| Method | Route | Attempts |
| --- | --- | ---: |
| POST | /orders/accept | 3 |
| POST | /drivers/assign | 2 |
| POST | /orders/cancel | 4 |
| POST | /parcels/label | 4 |
| GET | /quotes/delivery | 3 |
| POST | /pickups/confirm | 2 |
| POST | /orders/dispatch | 4 |
| GET | /depots | 4 |
| GET | /tracking | 4 |
| POST | /deliveries/record | 4 |
| POST | /deliveries/reschedule | 3 |
| POST | /parcels/void | 5 |
