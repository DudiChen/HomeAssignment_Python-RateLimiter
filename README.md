# Interview Home Assignment: Third-Party Rate Limiter Service

**Author:** David (Dudi) Chen  
**Date:** 23/12/2021  

---

## Overview

This project implements a lightweight **third-party rate-limiter web service**.

The service receives URL visit reports and determines whether a given URL should be **throttled** based on a configurable request rate within a defined time interval.

### Key Characteristics

- Implemented in **Python using Flask**
  - Flask was chosen over FastAPI to allow a quicker and simpler implementation while keeping the code readable and testable.
- **In-memory rate limiting**
  - No external databases or rate-limiting libraries are used.
- **Efficient and scalable**
  - Uses constant-time operations for adding/removing requests.
- **Readable, extensible, and testable design**
  - Separation of concerns between HTTP layer and rate-limit logic.

---

## Configuration

The service is configured via **environment variables**, which can be defined either directly in the operating system environment or inside a **`.env` file located at the project’s root directory**.

Using a `.env` file simplifies local development and keeps configuration separate from code.

### Required Environment Variables

| Variable      | Description |
|---------------|------------|
| `requestRate` | Maximum number of requests allowed within the interval |
| `interval`    | Time window (in milliseconds) for measuring the request rate |

### Example `.env` File

```env
requestRate=5
interval=60000
```

This configuration allows **5 requests per URL per 60 seconds**.

---

## API Specification

### Report a URL Visit

**Endpoint**
```http
POST /visit
```

**Headers**
```http
Content-Type: application/json
```

**Request Body**
```json
{
  "url": "http://www.test.com"
}
```

---

### Response

The API returns whether the given URL is currently throttled.

**Response Body**
```json
{
  "throttled": true
}
```

| Field       | Description |
|-------------|------------|
| `throttled` | `true` if the URL exceeded the allowed request rate, otherwise `false` |

---

## Behavior Rules

1. Each URL is rate-limited **independently**.
2. A URL is throttled once its request count reaches the configured limit within the interval.
3. A URL becomes **un-throttled automatically** once older requests fall outside the interval.
4. The service maintains **only recent request timestamps** to conserve memory.
5. No external libraries or databases are used for rate limiting.

---

## Implementation Explanation

### High-Level Design

The core idea is to track **recent visit timestamps per URL** and evaluate whether the count within the configured time window exceeds the allowed rate.

This is achieved using:

- A **dictionary (map)** keyed by URL
- A **deque (double-ended queue)** per URL holding timestamps of recent visits

---

### Why `deque`?

The `deque` data structure is ideal because:

- Appending new timestamps is **O(1)**
- Removing expired timestamps from the front is **O(1)**
- Memory usage is bounded by `requestRate`

This ensures both **CPU and memory efficiency**.

---

## Extensibility Considerations

This design allows easy future enhancements:

- Replace in-memory storage with Redis
- Add per-client or per-API-key rate limiting
- Introduce different rate limits per URL
- Add metrics or logging hooks

---

## Summary

This solution:

- Meets all assignment constraints
- Uses efficient data structures
- Avoids unnecessary complexity
- Emphasizes **clarity, correctness, and extensibility**

It demonstrates a production-oriented mindset while keeping the implementation minimal and easy to reason about.
