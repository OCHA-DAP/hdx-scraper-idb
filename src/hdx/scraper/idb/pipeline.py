#!/usr/bin/python
"""Idb scraper"""

import logging

from hdx.api.configuration import Configuration
from hdx.data.dataset import Dataset
from hdx.location.country import Country
from hdx.utilities.dateparse import parse_date
from hdx.utilities.retriever import Retrieve
from slugify import slugify

logger = logging.getLogger(__name__)


class Pipeline:
    def __init__(self, configuration: Configuration, retriever: Retrieve, tempdir: str):
        self._configuration = configuration
        self._retriever = retriever
        self._tempdir = tempdir

    def generate_datasets(self) -> list[Dataset]:
        metadata = self._retriever.download_json(self._configuration["metadata_url"])
        metadata = metadata["result"]

        start_date = metadata["temporal_start"]

        isos = []
        for location in metadata["spatial_coverage"]:
            country_name = location["label"]["en"]
            iso, _ = Country.get_iso3_country_code_fuzzy(country_name)
            isos.append(iso)

        datasets = []
        for name, dataset_info in self._configuration["datasets"].items():
            dataset_title = f"Latin America and the Caribbean: {name}"
            dataset_name = slugify(f"IDB-{name}")
            dataset = Dataset(
                {
                    "name": dataset_name,
                    "title": dataset_title,
                }
            )

            dataset.add_tags(dataset_info["tags"])
            dataset.add_country_locations(isos)

            # Add resources
            resource_ids = dataset_info["resources"]
            resources_info = [
                r for r in metadata["resources"] if r["id"] in resource_ids
            ]
            if len(resources_info) < len(resource_ids):
                logger.error(f"{name}: not all resources listed in config were found")
                continue
            if len(resources_info) > len(resource_ids):
                logger.error(f"{name}: duplicate resources found in metadata")
                continue
            resources_info_ids = [r["id"] for r in resources_info]
            resources_order = [resources_info_ids.index(rid) for rid in resource_ids]
            resources_info = [resources_info[index] for index in resources_order]

            resource_names = [r["name"] for r in resources_info]
            if len(resource_names) != len(set(resource_names)):
                for resource_name in set(resource_names):
                    if resource_names.count(resource_name) == 1:
                        continue
                    i = 1
                    for j, r in enumerate(resources_info):
                        if r["name"] == resource_name:
                            r["name"] = f"{resource_name} ({i})"
                            resources_info[j] = r
                            i += 1

            resource_list = ["- " + r["name"] for r in resources_info]
            dataset["notes"] = (
                self._configuration["notes"]
                + "  \n  \nThis dataset includes the following indicators:  \n"
                + "  \n".join(resource_list)
                + "  \n  \nFor links to individual indicator metadata and methodologies, see resource descriptions."
            )

            end_dates = []
            for resource_info in resources_info:
                end_dates.append(parse_date(resource_info["last_modified"]))
                download_url = f"https://data.iadb.org/datastore/dump/{resource_info['id']}?bom=True&format=csv"
                resource_descriptions = dataset_info.get("resource_descriptions", {})
                resource_description = resource_descriptions.get(resource_info["id"])
                if not resource_description:
                    resource_description = resource_info["description"]
                resource = {
                    "name": resource_info["name"],
                    "description": resource_description,
                    "url": download_url,
                    "format": "csv",
                }
                dataset.add_update_resource(resource)
            dataset.set_time_period(start_date, max(end_dates))
            datasets.append(dataset)

        return datasets
