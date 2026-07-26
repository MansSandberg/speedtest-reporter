from googleapiclient.discovery import build 
from googleapiclient.http import MediaFileUpload 
from google.oauth2.service_account import Credentials 
import os

SCOPES = ['https://www.googleapis.com/auth/drive']

def upload_or_update_file(service, file_name, mime_type, folder_id):
    try:
        print(f"Uploading {file_name} to the folder {folder_id} on Google Drive...")
        query = f"name='{os.path.basename(file_name)}' and parents='{folder_id}' and trashed=false"
        results = service.files().list(q=query, spaces='drive', fields='files(id, name)').execute()
        items = results.get('files', [])

        if items:
            file_id = items[0]['id']
            print(f"{file_name} exists. Updating file with ID {file_id}...")
            media = MediaFileUpload(file_name, mimetype=mime_type)
            updated_file = service.files().update(fileId=file_id, media_body=media).execute()
            print(f'Updated File {file_name} ID: {updated_file.get("id")}')
            return updated_file.get('id')
        else:
            print(f"{file_name} does not exist. Creating new file...")
            file_metadata = {'name': os.path.basename(file_name), 'parents': [folder_id]}
            media = MediaFileUpload(file_name, mimetype=mime_type)
            file = service.files().create(body=file_metadata, media_body=media, fields='id').execute()
            print(f'Created File {file_name} ID: {file.get("id")}')
            return file.get('id')
    except Exception as e:
        print(f"An error occurred while uploading or updating the file {file_name}: {e}")
        return None

def main():
    creds = None
    if os.path.exists('<path-to-folder>/service_account.json'):
        creds = Credentials.from_service_account_file('<path-to-folder>/service_account.json', scopes=SCOPES)
    else:
        print("Service account key file not found.")
        return

    try:
        print("Authenticating...")
        service = build('drive', 'v3', credentials=creds)
        print("Authentication successful.")
    except Exception as e:
        print(f"An error occurred during authentication: {e}")
        return

    folder_id = '1pTuiFyYxQ4fojHDyj-7UO8nJabskN67f'  # Replace with your shared folder ID

    files_to_upload = [
        ('<path-to-folder>/speed_log.csv', 'text/csv'),
        ('<path-to-folder>/graf.png', 'image/png'),
        ('<path-to-folder>/trend.png', 'image/png')
    ]

    file_ids = []
    for file_name, mime_type in files_to_upload:
        print(f"Processing {file_name}...")
        file_id = upload_or_update_file(service, file_name, mime_type, folder_id)
        if file_id:
            file_ids.append(file_id)
        else:
            print(f"Failed to upload or update the file {file_name}")

    print("Process completed.")
    print(f"Uploaded/Updated file IDs: {file_ids}")

if __name__ == '__main__':
    main()
