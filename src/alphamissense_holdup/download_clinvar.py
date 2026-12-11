from pathlib import Path

import requests

clinvar_folder = Path("data/raw/clinvar")

# 2023-09 is the last monthly release before AlphaMissense came out (Sept 19, 2023)
# 2026-12 is the newest release when I started the project
clinvar_urls = {
    "2023-09": "https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/archive/2023/variant_summary_2023-09.txt.gz",
    "2026-12": "https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/archive/variant_summary_2026-12.txt.gz",
}


def main():
    clinvar_folder.mkdir(parents=True, exist_ok=True)

    for month, url in clinvar_urls.items():
        file_path = clinvar_folder / f"variant_summary_{month}.txt.gz"

        if file_path.exists():
            print(f"already have {file_path.name}")
            continue

        print(f"downloading {month}...")
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        file_path.write_bytes(response.content)
        print(f"saved {file_path.name}")


if __name__ == "__main__":
    main()