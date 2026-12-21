from src.routines.networks import NetworkRoutines
from src.routines.sites import SiteRoutines
from src.methods.methods import Methods


token = ""

session = Methods(token)

sites = SiteRoutines(session)
site_id = sites._retrieve_site_id(session)

networks = NetworkRoutines(session, site_id)

networks._process_additions(session)
# networks._export_networks(session)
# networks._process_removals(session)
