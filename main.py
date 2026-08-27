import requests
import sys

def fetch_repo_data(repo_path):
    try:
        owner, repo = repo_path.split("/")
    except ValueError:
        print(f"Invalid format: '{repo_path}' — expected 'owner/repo'.")
        return None
    url = f"https://api.github.com/repos/{owner}/{repo}"

    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.RequestException:
        print("Network failure")
        return None
    
    return response


def main(repo_list):
    success = 0
    failed = 0
    for repo_path in repo_list:
        response = fetch_repo_data(repo_path)
        

        if response is None:
            failed += 1
            continue

        if response.status_code == 200:
            data = response.json()
            print(f"Success: {data.get('full_name')} - {data.get('stargazers_count')} stars")
            print(f"Status code: {response.status_code}")
            success += 1
        else:
            failed += 1

            if response.status_code == 404:
                print("Resource Not Found (404): Repository does not exist.")
                print(f"Status code: {response.status_code}")

            elif response.status_code == 403:
                if response.headers.get("X-RateLimit-Remaining") == "0":
                    print(f"Rate Limited: You have hit the API rate limit")
                    print(f"Status code: {response.status_code}")
                else:
                    print(f"Forbidden: Access denied.")
                    print(f"Status code: {response.status_code}")

            elif 400 <= response.status_code < 500:
                print(f"Request Mistake ({response.status_code}): Client error.")

            elif 500 <= response.status_code < 600:
                print(f"GitHub Server Error ({response.status_code}): Server error.")

            else:
                print(f"Unexpected status code: {response.status_code}")

    print("\nBatch Summary:")
    print(f"Successful: {success}")
    print(f"Failed: {failed}")
if __name__ == "__main__":
    main(sys.argv[1:])
