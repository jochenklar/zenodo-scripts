import logging
import os

import requests
from dotenv import load_dotenv
from rich.logging import RichHandler

load_dotenv()

logging.basicConfig(level='INFO', format='%(message)s', handlers=[RichHandler()])

base_url = os.getenv('ZENODO_URL').rstrip('/')
token = os.getenv('ZENODO_TOKEN')

headers = {
    'Authorization': f'Bearer {token}'
}

response = requests.get(f'{base_url}/api/user/records?size=100', headers=headers)
data = response.json()

for record in data['hits']['hits']:
    if record['status'] == 'draft' and not record['submitted']:
        logging.info('deleting id=%s title="%s"', record['id'], record['title'])
        requests.delete(f"{base_url}/api/records/{record['id']}/draft", headers=headers)
