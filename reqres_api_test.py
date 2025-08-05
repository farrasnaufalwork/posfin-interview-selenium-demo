import requests
import asyncio
import platform

FPS = 60

async def main():
    setup()

    while True:
        update_loop()  # Update status test
        await asyncio.sleep(1.0 / FPS)  # Kontrol frame rate (bila diperlukan)

def setup():
    pass 

def update_loop():
    pass

def test_api_status_code_and_email():
    # Lakukan GET request ke API
    url = "https://reqres.in/api/users?page=2"
    response = requests.get(url)

    # Validasi status code 200
    assert response.status_code == 200, f"Status code expected 200, but got {response.status_code}"

    # Parse response JSON
    data = response.json()
    
    # Verifikasi setiap email mengandung @reqres.in
    for user in data.get("data", []):
        assert "@reqres.in" in user.get("email", ""), f"Email {user.get('email')} does not contain @reqres.in"

if platform.system() == "Emscripten":
    asyncio.ensure_future(main())
else:
    if __name__ == "__main__":
        asyncio.run(main())