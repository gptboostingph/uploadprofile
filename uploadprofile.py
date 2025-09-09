import requests
import os
import random
import time

def upload_user_profile_pic(user_access_token, folder_path, user_agent=None):
    try:
        files_in_folder = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
        if not files_in_folder:
            print("❌ No files found in folder.")
            return {'error': "No files found in folder"}

        chosen_file = random.choice(files_in_folder)
        file_path = os.path.join(folder_path, chosen_file)

        with open(file_path, 'rb') as file:
            files = {'source': file}
            data = {'access_token': user_access_token}
            headers = {}
            if user_agent:
                headers['User-Agent'] = user_agent

            url = 'https://graph.facebook.com/me/picture'
            response = requests.post(url, files=files, data=data, headers=headers)
            response.raise_for_status()

            try:
                result = response.json()
            except:
                result = response.text

        os.remove(file_path)
        print(f"✅ Uploaded and deleted: {chosen_file}")
        return result

    except requests.exceptions.RequestException as e:
        print(f"⚠️ Request error: {str(e)}")
        return {'error': str(e)}
    except Exception as e:
        print(f"⚠️ Unexpected error: {str(e)}")
        return {'error': str(e)}


TOKEN_FILE = r"/sdcard/boostphere/no_profile"
FOLDER_PATH = r"/sdcard/Pictures/Female"

def parse_token_line(line):
    parts = line.split("|")
    if len(parts) >= 6:
        access_token = parts[2]  # the actual Facebook access token
        user_agent = parts[5]    # the last part, can be used as User-Agent
        return access_token, user_agent
    return None, None

if __name__ == "__main__":
    # Read all token lines
    with open(TOKEN_FILE, 'r', encoding='utf-8') as f:
        token_lines = [line.strip() for line in f if line.strip()]

    for line in token_lines:
        access_token, user_agent = parse_token_line(line)
        if access_token:
            result = upload_user_profile_pic(access_token, FOLDER_PATH, user_agent)
            print(result)
        
        time.sleep(random.uniform(2, 5))
