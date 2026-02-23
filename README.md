### Prerequisites
```bash
pip install fastapi uvicorn pydantic
```

### Start the Server
```bash
uvicorn app:app --reload
```

The server will start at `http://localhost:8000`

### Access Documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Testing Examples

### Test 1.1 - Get JSON
```bash
curl http://localhost:8000/
```

### Test 1.2 - Get HTML
```bash
curl http://localhost:8000/html
```

### Test 1.3 - Calculator
```bash
curl -X POST http://localhost:8000/calculate \
  -H "Content-Type: application/json" \
  -d '{"num1": 5, "num2": 10}'
```

### Test 1.4 - Get User
```bash
curl http://localhost:8000/users
```

### Test 1.5 - Check Age
```bash
curl -X POST http://localhost:8000/user \
  -H "Content-Type: application/json" \
  -d '{"name": "John", "age": 25}'
```

### Test 2.1 - Submit Feedback
```bash
curl -X POST http://localhost:8000/feedback \
  -H "Content-Type: application/json" \
  -d '{"name": "John", "message": "Excellent application!"}'
```

### Test 2.2 - Invalid Feedback (Forbidden Word)
```bash
curl -X POST http://localhost:8000/feedback \
  -H "Content-Type: application/json" \
  -d '{"name": "John", "message": "Это такой кринж здесь"}'
```
Expected: HTTP 422 with validation error

### Test 2.2 - Invalid Feedback (Short Name)
```bash
curl -X POST http://localhost:8000/feedback \
  -H "Content-Type: application/json" \
  -d '{"name": "J", "message": "This is a valid message"}'
```
Expected: HTTP 422 with validation error