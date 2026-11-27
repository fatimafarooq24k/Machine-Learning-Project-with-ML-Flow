from setuptools import setup, find_packages

setup(
    name="mlProject",
    version="0.0.1",
    author="Fatima",
    packages=find_packages(where="src"),
    package_dir={"": "src"}
)