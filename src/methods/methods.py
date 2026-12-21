from src.configuration.configuration import ConfigurationParser
from urllib3.exceptions import InsecureRequestWarning
from requests.adapters import HTTPAdapter
from requests import Request, Session
from urllib3.util import Retry
import requests
import logging
import urllib3
import yaml
import sys
import os

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

logging.basicConfig(format='%(levelname)s:%(message)s', level=logging.INFO)

class Methods:

    def __init__(self,
                 token: str) -> None:
        configuration = ConfigurationParser()._parse_configuration()
        if configuration:
            self.site = configuration['site']
            self.headers = {
                    'Accept': 'application/json',
                    'X-API-KEY': token
                }
            self.url = f"https://{configuration['fqdn']}/proxy"
            self.session = Session()
            retries = Retry(
                total=3,
                backoff_factor=0.1,
                status_forcelist=[429],
                allowed_methods={'POST','GET'},
            )
            self.session.mount('https://', HTTPAdapter(max_retries=retries))
        else:
            logging.error("Initialization failed")
            sys.exit(1)

    def _read_definition(self, definition: str) -> None:
        if os.path.exists(definition):
            data = ""
            with open(definition, 'r') as fobj:
                data = yaml.safe_load(fobj)
            return data
        else:
            logging.error(f"Failed to locate: {definition}")
            return None

    def _execute_get_request(self, resource: str) -> None:
        try:
            req = self.session.get(url=f"{self.url}/{resource}",
                                    headers=self.headers,
                                    verify=False)
            if req.status_code == 200:
                if 'data' in req.json().keys():
                    return req.json()['data']
                else:
                    return req.json()
            else:
                logging.error(f"Error: {req.content}")
                return None
        except requests.exceptions.RequestException as e:
            logging.exception(f"Exception raised: {e}")
        
    def _execute_post_request(self,
                              resource: str,
                              payload: dict) -> bool:
        try:
            req = self.session.post(url=f"{self.url}/{resource}",
                                    headers=self.headers,
                                    json=payload,
                                    verify=False)
            if req.status_code == 201:
                logging.info("POST Request Succeeded")
                return True
            else:
                logging.error("POST Request Failed")
                return False
        except requests.exceptions.RequestException as e:
            logging.exception(f"Exception raised: {e}")
    
    def _execute_delete_request(self,
                                resource: str) -> bool:
        try:
            req = self.session.delete(url=f"{self.url}/{resource}",
                                      headers=self.headers,
                                      verify=False)
            if req.status_code == 200:
                logging.info("DELETE Request Succeeded")
                return True
            else:
                logging.error("DELETE Request Failed")
                return False
        except requests.exceptions.RequestException as e:
            logging.exception(f"Exception raised: {e}")

    