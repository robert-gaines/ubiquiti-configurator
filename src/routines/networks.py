from src.methods.methods import Methods
import logging
import yaml
import os

logging.basicConfig(format='%(levelname)s:%(message)s', level=logging.INFO)

class NetworkRoutines:

    # Export networks
    # Identify new networks

    def __init__(self, Methods: object, site_id: str) -> None:
        self.site_id = site_id
        super().__init__()

    def _retrieve_network_ids(self, Methods: object) -> list:
        ''' Retrieve network IDs '''
        try:
            networks = \
                Methods._execute_get_request(
                    f'network/integration/v1/sites/{self.site_id}/networks')
            return [network['id'] for network in networks]
        except Exception as e:
            logging.exception(f"[Networks] Exception raised: {e}")

    def _export_networks(self, Methods: object) -> None:
        ''' Export network definitions '''
        network_data = {}
        try:
            net_ids = self._retrieve_network_ids(Methods)
            for network in net_ids:
                definition = \
                    Methods._execute_get_request(
                        f'network/integration/v1/sites/{self.site_id}/networks/{network}')
                if definition:
                    network_data[definition['id']] = definition
            with open("modules/networks/definitions.yaml", "w") as fobj:
                yaml.safe_dump(network_data, fobj,
                               explicit_start=True,
                               sort_keys=False)
            logging.info("[Networks] Exported definitions")
        except Exception as e:
            logging.exception(f"[Networks] Exception raised: {e}")

    def _read_local_definitions(self, Methods: object) -> None:
        ''' Ingest network definition file '''
        if os.path.exists("modules/networks/definitions.yaml"):
            with open("modules/networks/definitions.yaml", 'r') as fobj:
                definitions = yaml.safe_load(fobj)
            return definitions
        else:
            logging.error("[Networks] Failed to locate definition file")

    def _process_additions(self, Methods: object) -> None:
        ''' Identify new networks defined locally '''
        network_ids = self._retrieve_network_ids(Methods)
        local_definitions = self._read_local_definitions(Methods)
        for definition in local_definitions.keys():
            if definition not in network_ids:
                excess_keys = ['id', 'metadata', 'default']
                try:
                    del local_definitions[definition]['id']
                    del local_definitions[definition]['metadata']
                    del local_definitions[definition]['default']
                except Exception as e:
                    pass
                if self._create_network(Methods, local_definitions[definition]):
                    self._export_networks(Methods)

    def _process_removals(self, Methods: object) -> None:
        ''' Process definition removals '''
        network_ids = self._retrieve_network_ids(Methods)
        local_definitions = self._read_local_definitions(Methods)
        for id in network_ids:
            if id not in local_definitions.keys():
                logging.info(f"[Networks] Removing: {id}")
                if self._delete_network(Methods, id):
                    logging.info(f"[Networks] Removed: {id}")
                    self._export_networks(Methods)

    def _create_network(self, Methods: object, payload: dict) -> None:
        if Methods._execute_post_request(f'network/integration/v1/sites/{self.site_id}/networks',
                                         payload):
            return True
        else:
            return False

    def _delete_network(self, Methods: object, id: str) -> None:
        if Methods._execute_delete_request(f'network/integration/v1/sites/{self.site_id}/networks/{id}'):
            return True
        else:
            return False



    
