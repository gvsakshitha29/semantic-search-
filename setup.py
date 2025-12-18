from setuptools import setup, find_packages

setup(
    name="semantic-search",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "sentence-transformers",
        "faiss-cpu",
        "scikit-learn",
        "numpy",
        "pandas",
    ],
)
