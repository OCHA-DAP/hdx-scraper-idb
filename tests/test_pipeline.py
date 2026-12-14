from os.path import join

from hdx.utilities.downloader import Download
from hdx.utilities.path import temp_dir
from hdx.utilities.retriever import Retrieve

from hdx.scraper.idb.pipeline import Pipeline


class TestPipeline:
    def test_pipeline(self, configuration, fixtures_dir, input_dir, config_dir):
        with temp_dir(
            "TestIDB",
            delete_on_success=True,
            delete_on_failure=False,
        ) as tempdir:
            with Download(user_agent="test") as downloader:
                retriever = Retrieve(
                    downloader=downloader,
                    fallback_dir=tempdir,
                    saved_dir=input_dir,
                    temp_dir=tempdir,
                    save=False,
                    use_saved=True,
                )
                pipeline = Pipeline(configuration, retriever, tempdir)
                datasets = pipeline.generate_datasets()
                assert len(datasets) == 11

                dataset = datasets[0]
                dataset.update_from_yaml(
                    path=join(config_dir, "hdx_dataset_static.yaml")
                )
                assert dataset == {
                    "name": "idb-demographic-social-indicators",
                    "title": "Latin America and the Caribbean: Demographic social indicators",
                    "tags": [
                        {
                            "name": "population",
                            "vocabulary_id": "b891512e-9516-4bf5-962a-7a289772a2a1",
                        },
                        {
                            "name": "gender",
                            "vocabulary_id": "b891512e-9516-4bf5-962a-7a289772a2a1",
                        },
                    ],
                    "groups": [
                        {"name": "arg"},
                        {"name": "bhs"},
                        {"name": "jam"},
                        {"name": "pan"},
                        {"name": "ury"},
                        {"name": "ven"},
                        {"name": "brb"},
                        {"name": "per"},
                        {"name": "pri"},
                        {"name": "sur"},
                        {"name": "tto"},
                        {"name": "blz"},
                        {"name": "cri"},
                        {"name": "dom"},
                        {"name": "ecu"},
                        {"name": "bol"},
                        {"name": "bra"},
                        {"name": "chl"},
                        {"name": "col"},
                        {"name": "slv"},
                        {"name": "mex"},
                        {"name": "nic"},
                        {"name": "gtm"},
                        {"name": "guy"},
                        {"name": "hti"},
                        {"name": "hnd"},
                    ],
                    "notes": "This dataset contains data from the Inter-American Development Bank's [Open Data Catalog](https://data.iadb.org/). The Social Indicators of Latin America and the Caribbean database offers a comprehensive view of social development trends across 21 countries in the region, spanning from 1990 to the present. This unique database compiles and standardizes social indicators using national household surveys, census data, and other validated sources, providing a robust foundation for regional comparisons.  \n  \nThis dataset includes the following indicators:  \n- Total population  \n- Percentage of men in population  \n- Percentage of women in population  \n- Dependency ratio  \n- Percentage of population ages 0-15  \n- Percentage of population ages 16-30  \n- Percentage of population ages 31-45  \n- Percentage of population ages 46-60  \n- Percentage of population ages 61-75  \n- Percentage of population ages 76 and above  \n  \nFor links to individual indicator metadata and methodologies, see resource descriptions.",
                    "dataset_date": "[1986-01-01T00:00:00 TO 2026-09-07T23:59:59]",
                    "license_id": "cc-by",
                    "methodology": "Direct Observational Data/Anecdotal Data",
                    "caveats": "These indicators are not intended to serve as official statistics for individual countries, but rather to provide a standardized regional perspective.",
                    "dataset_source": "Inter-American Development Bank",
                    "package_creator": "HDX Data Systems Team",
                    "private": False,
                    "maintainer": "09842f0d-7005-4430-9675-9de547e68d84",
                    "owner_org": "2df1d0ff-527b-4707-8b10-6a87d0cdab26",
                    "data_update_frequency": 365,
                }

                resources = dataset.get_resources()
                assert resources == [
                    {
                        "name": "Total population",
                        "description": "Total population",
                        "url": "https://data.iadb.org/datastore/dump/99decb38-0d70-439f-9cd2-c5bb87b918a1?bom=True&format=csv",
                        "format": "csv",
                    },
                    {
                        "name": "Percentage of men in population",
                        "description": "Percentage of men in population",
                        "url": "https://data.iadb.org/datastore/dump/a77e7278-09ca-4f0a-9aaa-9189069869e9?bom=True&format=csv",
                        "format": "csv",
                    },
                    {
                        "name": "Percentage of women in population",
                        "description": "Percentage of women in population",
                        "url": "https://data.iadb.org/datastore/dump/9d637d47-3934-40d8-a460-c676e60dee46?bom=True&format=csv",
                        "format": "csv",
                    },
                    {
                        "name": "Dependency ratio",
                        "description": "Ratio of the number of children (0-14 years old) and older persons (65 years or over) to the working-age population (15-64 years old)",
                        "url": "https://data.iadb.org/datastore/dump/e6952e83-0715-47a1-a549-9690664ac6d1?bom=True&format=csv",
                        "format": "csv",
                    },
                    {
                        "name": "Percentage of population ages 0-15",
                        "description": "Percentage of population under 15 years of age",
                        "url": "https://data.iadb.org/datastore/dump/804857a0-cbda-4e89-9e1a-972a2a400c84?bom=True&format=csv",
                        "format": "csv",
                    },
                    {
                        "name": "Percentage of population ages 16-30",
                        "description": "Percentage of the population aged 15 to 30 years old",
                        "url": "https://data.iadb.org/datastore/dump/f05cbdfd-f13f-4cfa-be88-b5a2df86cac4?bom=True&format=csv",
                        "format": "csv",
                    },
                    {
                        "name": "Percentage of population ages 31-45",
                        "description": "Percentage of the population aged 31 to 45 years old",
                        "url": "https://data.iadb.org/datastore/dump/b452da71-01db-4faa-bd8c-79ea7d89505a?bom=True&format=csv",
                        "format": "csv",
                    },
                    {
                        "name": "Percentage of population ages 46-60",
                        "description": "Percentage of the population aged 46 to 60 years old",
                        "url": "https://data.iadb.org/datastore/dump/7bfa6198-02c8-4a58-aa3a-5b86e08694e8?bom=True&format=csv",
                        "format": "csv",
                    },
                    {
                        "name": "Percentage of population ages 61-75",
                        "description": "Percentage of the population aged 61 to 75 years old",
                        "url": "https://data.iadb.org/datastore/dump/86f73877-0e68-443f-ac43-b8400eefb7ff?bom=True&format=csv",
                        "format": "csv",
                    },
                    {
                        "name": "Percentage of population ages 76 and above",
                        "description": "Percentage of the population aged 76 years or older",
                        "url": "https://data.iadb.org/datastore/dump/1dd1c6f7-7f32-4036-af69-4575e721716b?bom=True&format=csv",
                        "format": "csv",
                    },
                ]
