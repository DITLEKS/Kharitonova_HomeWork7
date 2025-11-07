import requests

# Новый пост
new_post = {
    'title': 'My New Post',
    'body': 'This is a new post',
    'userId': 1
}

# POST запрос
response = requests.post(
    'https://jsonplaceholder.typicode.com/posts',
    json=new_post
)

if response.status_code == 201:
    result = response.json()
    print(f"Post created with ID: {result['id']}")
    print(f"Content: {result}")
else:
    print(f"Error: {response.status_code}")

def get_data_with_error_handling(url):
    try:
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            print("Success! Data received.")
            return response.json()
        elif response.status_code == 404:
            print("Error 404: Resource not found")
        elif response.status_code == 400:
            print("Error 400: Bad request")
        elif response.status_code >= 500:
            print(f"Error {response.status_code}: Server error")
        else:
            print(f"Error {response.status_code}")
            
    except requests.exceptions.Timeout:
        print("Error: Request timeout")
    except requests.exceptions.ConnectionError:
        print("Error: Connection error")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

# Пример использования
get_data_with_error_handling('https://jsonplaceholder.typicode.com/posts/1')