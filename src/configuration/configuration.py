import logging
import yaml
import os

logging.basicConfig(format='%(levelname)s:%(message)s', level=logging.INFO)

class ConfigurationParser:

    def __init__(self)-> None:
        return

    def _parse_configuration(self)-> None:
        ''' Locate and parse the configuration file '''
        if os.path.exists('src/configuration/configuration.yaml'):
            logging.info("Located configuration file")
            with open('src/configuration/configuration.yaml', 'r') as fobj:
                configuration = yaml.safe_load(fobj)
            return configuration['configuration']
        else:
            logging.error("Failed to locate the configuration file")
            return None