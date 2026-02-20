import nltk
import subprocess
import sys

def download_models():
    print("Downloading NLTK data...")
    nltk_packages = ['punkt', 'punkt_tab', 'averaged_perceptron_tagger', 'wordnet', 'omw-1.4']
    for package in nltk_packages:
        print(f"Downloading {package}...")
        try:
            nltk.download(package, quiet=True)
            print(f"✓ {package} downloaded")
        except Exception as e:
            print(f"✗ Failed to download {package}: {e}")

    print("\nDownloading spaCy model (en_core_web_sm)...")
    try:
        subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
        print("✓ en_core_web_sm downloaded")
    except subprocess.CalledProcessError:
        print("✗ Failed to download en_core_web_sm")
    except Exception as e:
        print(f"✗ Error downloading spaCy model: {e}")

if __name__ == "__main__":
    download_models()
