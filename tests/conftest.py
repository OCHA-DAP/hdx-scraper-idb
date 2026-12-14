from os.path import join

import pytest
from hdx.api.configuration import Configuration
from hdx.api.locations import Locations
from hdx.data.vocabulary import Vocabulary
from hdx.location.country import Country
from hdx.utilities.useragent import UserAgent


@pytest.fixture(scope="session")
def fixtures_dir():
    return join("tests", "fixtures")


@pytest.fixture(scope="session")
def input_dir(fixtures_dir):
    return join(fixtures_dir, "input")


@pytest.fixture(scope="session")
def config_dir(fixtures_dir):
    return join("src", "hdx", "scraper", "idb", "config")


@pytest.fixture(scope="session")
def configuration(config_dir):
    UserAgent.set_global("test")
    Configuration._create(
        hdx_read_only=True,
        hdx_site="prod",
        project_config_yaml=join(config_dir, "project_configuration.yaml"),
    )
    # Change locations below to match those needed in tests
    Locations.set_validlocations(
        [
            {"name": "arg", "title": "Argentina"},
            {"name": "bhs", "title": "Bahamas"},
            {"name": "brb", "title": "Barbados"},
            {"name": "blz", "title": "Belize"},
            {"name": "bol", "title": "Bolivia (Plurinational State of)"},
            {"name": "bra", "title": "Brazil"},
            {"name": "chl", "title": "Chile"},
            {"name": "col", "title": "Colombia"},
            {"name": "cri", "title": "Costa Rica"},
            {"name": "dom", "title": "Dominican Republic"},
            {"name": "ecu", "title": "Ecuador"},
            {"name": "slv", "title": "El Salvador"},
            {"name": "gtm", "title": "Guatemala"},
            {"name": "guy", "title": "Guyana"},
            {"name": "hti", "title": "Haiti"},
            {"name": "hnd", "title": "Honduras"},
            {"name": "jam", "title": "Jamaica"},
            {"name": "mex", "title": "Mexico"},
            {"name": "nic", "title": "Nicaragua"},
            {"name": "pan", "title": "Panama"},
            {"name": "per", "title": "Peru"},
            {"name": "pri", "title": "Puerto Rico"},
            {"name": "pry", "title": "Paraguay"},
            {"name": "sur", "title": "Suriname"},
            {"name": "tto", "title": "Trinidad and Tobago"},
            {"name": "ury", "title": "Uruguay"},
            {"name": "ven", "title": "Venezuela (Bolivarian Republic of)"},
        ]
    )
    Country.countriesdata(False)
    Vocabulary._approved_vocabulary = {
        "tags": [
            {"name": tag}
            # Change tags below to match those needed in tests
            for tag in (
                "disability",
                "economics",
                "education",
                "education facilities-schools",
                "employment",
                "gender",
                "health",
                "migration",
                "mortality",
                "population",
                "poverty",
                "socioeconomics",
                "urban",
                "water sanitation and hygiene-wash",
            )
        ],
        "id": "b891512e-9516-4bf5-962a-7a289772a2a1",
        "name": "approved",
    }
    return Configuration.read()
