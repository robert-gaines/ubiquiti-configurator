from src.methods.methods import Methods
import logging

logging.basicConfig(format='%(levelname)s:%(message)s', level=logging.INFO)

class SiteRoutines:


    def __init__(self, Methods) -> str:
        super().__init__()

    def _retrieve_site_id(self, Methods) -> None:
        ''' Using the site name in the config file, retrieve site ID '''
        try:
            sites = Methods._execute_get_request("network/integration/v1/sites")
            if sites:
                for site in sites:
                    if site['internalReference'] == Methods.site:
                        return site['id']
            else:
                return None
        except Exception as e:
            logging.exception(f"[Sites] Exception raised: {e}")
            return None
