from urllib import request
import os
import requests
import zipfile
from src.mlProject import logger
from src.mlProject.utils.common import get_size
from pathlib import Path
from src.mlProject.config.configuration import DataIngestionConfig

class DataIngestion:
    def __init__(self, config: DataIngestionConfig):
        self.config = config

    def download_file(self):
        if not os.path.exists(self.config.local_data_file):

            try:
                response = requests.get(
                    self.config.source_URL,
                    timeout=120
                )
                response.raise_for_status()

            except requests.exceptions.RequestException as e:
                print(type(e).__name__, e)
                raise

            with open(self.config.local_data_file, "wb") as f:
                f.write(response.content)

            logger.info("Dataset downloaded successfully.")

        else:
            logger.info(
                f"File already exists of size: "
                f"{get_size(Path(self.config.local_data_file))}"
            )

    def extract_zip_file(self):
        unzip_path = self.config.unzip_dir
        with zipfile.ZipFile(self.config.local_data_file, 'r') as zip_ref:
            zip_ref.extractall(unzip_path)