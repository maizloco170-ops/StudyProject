import logging.config
from os import path

lof_file_name = path.join(path.dirname(path.abspath(__file__)), "logging.ini")
logging.config.fileConfig(lof_file_name)

pytest_plugins = [
    "src.fixtures",
    "src.helpers.opening_site",
    "src.actions.actions"
]