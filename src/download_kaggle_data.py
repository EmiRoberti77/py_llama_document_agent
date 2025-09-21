import os
import argparse
import kagglehub
KAGGLE_CACHE_DIR = 'KAGGLE_CACHE_DIR'

def download_dataset(download_path=None):
    global KAGGLE_CACHE_DIR
    if download_path:
        os.makedirs(download_path, exist_ok=True)
        os.environ[KAGGLE_CACHE_DIR] = download_path
        print(os.environ.get(KAGGLE_CACHE_DIR))
    
    path = kagglehub.dataset_download("joebeachcapital/world-population-by-country-2023")
    print("Path to dataset files:", path)
    return path

def main():
    ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    DATA = 'data'
    path = os.path.join(ROOT, DATA)
    download_dataset(path)

if __name__ == "__main__":
    main()