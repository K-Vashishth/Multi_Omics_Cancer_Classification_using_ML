"""File locations used by every notebook.

The notebooks are in this repository; the data, the trained models and the results are in the archive
(Zenodo, DOI to be added). Unzip the archive into a folder named `archive` next to this file, or set
MOCC_ARCHIVE_DIR to its location before starting Jupyter. Single locations can be changed with the
environment variables below.
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
ARCHIVE_DIR = os.environ.get("MOCC_ARCHIVE_DIR", os.path.join(ROOT, "archive"))

# Processed TCGA matrices: x_rna_3omics.pickle, x_miRNA_3omics.pickle, x_DNAm_3omics.pickle, y_3omics.pickle
DATA_DIR = os.environ.get("MOCC_DATA_DIR", os.path.join(ARCHIVE_DIR, "data", "omics_datasets"))

# Sample IDs of the training, validation and test sets (shared by every model)
SPLIT_FILE = os.environ.get("MOCC_SPLIT_FILE", os.path.join(ARCHIVE_DIR, "data", "splits", "train_val_test_ids.json"))

# Small TCGA test subset and the training min-max scaling parameters (used by the archive's reproduction notebook)
SUBSET_FILE = os.path.join(ARCHIVE_DIR, "data", "test_subset", "tcga_test_subset.npz")
SCALER_FILE = os.path.join(ARCHIVE_DIR, "data", "test_subset", "minmax_scaling_parameters.npz")

# Trained VAE weights (.keras) and trained classifiers (single_omic/, dual_omic/, triple_omic/)
WEIGHTS_DIR = os.environ.get("MOCC_WEIGHTS_DIR", os.path.join(ARCHIVE_DIR, "models", "vae_weights"))
MODEL_DIR = os.environ.get("MOCC_MODEL_DIR", os.path.join(ARCHIVE_DIR, "models", "classifiers"))

# Values reported in the paper (read only)
RESULTS_DIR = os.path.join(ARCHIVE_DIR, "results")

# External validation: GDC / GEO downloads and the harmonized cohorts (the archive holds the harmonized cohorts,
# so the scoring part of the external validation notebook can be run without downloading anything)
EXTERNAL_INPUT_DIR = os.path.join(ARCHIVE_DIR, "external_validation", "inputs")
HARM_DIR = os.environ.get("MOCC_HARM_DIR", os.path.join(ARCHIVE_DIR, "external_validation", "harmonized"))
WORK_DIR = os.environ.get("MOCC_WORK_DIR", os.path.join(ROOT, "external_downloads"))

# New outputs
OUTPUT_DIR = os.environ.get("MOCC_OUTPUT_DIR", os.path.join(ROOT, "outputs"))
os.makedirs(OUTPUT_DIR, exist_ok=True)
