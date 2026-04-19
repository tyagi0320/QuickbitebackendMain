from jose import jwt

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjozLCJyb2xlIjoidXNlciIsImV4cCI6MTc3NjYyMDI1NSwidHlwZSI6ImFjY2VzcyJ9.C6_NL18l-lIdXNZ1GA1-useA9-Fq8LfZGAYo2Q0DRj0"

payload = jwt.decode(
    token,
    "3ca4ebf4b8444723249906846275b6d7e8c94faf7a18829c4e052fd4ce9e71bf",
    algorithms=["HS256"]
)

print(payload)