# Multi-omics cancer classification with VAE latent representations and classical classifiers

Notebooks for the paper *Multi-Omics Cancer Detection and Classification using Machine Learning* (Vashishth, Shao and Azad).

The pipeline classifies 10,313 TCGA samples into 33 classes (32 cancer types and normal tissue) from DNA methylation,
RNA-seq and miRNA-seq data. Following CancerNet, one variational autoencoder (VAE) per omics layer (encoder
1,000-500-100, mirrored decoder, classification head on the latent vector) compresses each sample to a 100-dimensional
latent vector. Logistic Regression, Random Forest, SVM and XGBoost are then trained on the frozen latent vectors of single
omics, or on their concatenation for dual and triple omics, with hyperparameters tuned by Optuna. All models use the same
split: 6,187 training, 2,063 validation and 2,063 test samples.

## Contents

| Path | Contents |
|---|---|
| `notebooks/1_VAE/` | The 7 VAE models: 3 single-omics VAEs (their encoders feed every classifier) and 4 early-fusion VAEs; each notebook trains the VAE and evaluates its own classification head (the integrated model) |
| `notebooks/2_classifiers/` | The 28 classifier models (4 classifiers x 7 omics combinations): latent vectors, Optuna search, final model, test report, figures, latent-space SHAP |
| `notebooks/External_validation.ipynb` | Builds the CPTAC-3 and GEO cohorts on the TCGA feature space and scores all 35 models on them |
| `config.py` | Data, model and output locations used by every notebook |

## Archive (data, trained models, results)

The data split, processed TCGA matrices, trained VAE weights and classifiers, harmonized external cohorts, expected
results, and the code and results of the additional experiments (reproduction check, MLP, MOGONET, classifiers without the
VAE, bootstrap tests, gene-level SHAP) are archived at Zenodo: **DOI to be added**.

Unzip the archive into a folder named `archive` in the repository root (or set `MOCC_ARCHIVE_DIR` to its location).
`config.py` then finds everything.

## Installation

Tested with Python 3.12 on Ubuntu Linux with an NVIDIA GeForce RTX 4080 SUPER (16 GB) GPU and 64 GB RAM.

```bash
git clone https://github.com/X-k-V/Multi_Omics_Cancer_Classification_using_ML.git
cd Multi_Omics_Cancer_Classification_using_ML
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

A CUDA GPU is needed to train the VAEs in reasonable time (about 8 min per 200 epochs for the RNA VAE on the GPU above)
and is used by the XGBoost notebooks (`device="cuda"`, CuPy arrays). On a CPU, remove the `device` argument and the
`cp.asarray` lines in the XGBoost notebooks.

## Running

1. `notebooks/1_VAE/VAE_DNA.ipynb`, `VAE_RNA.ipynb`, `VAE_miRNA.ipynb`: train the three single-omics VAEs (training runs
   only when the weights file does not exist, so with the archived weights the notebooks evaluate the released models)
   and evaluate their classification heads. The four early-fusion notebooks do the same for the early-fusion VAEs.
2. `notebooks/2_classifiers/`: in each notebook, sections 1-3 compute the latent vectors, section 4 runs the Optuna search
   (100 trials, 10-fold cross-validation on the combined training and validation sets, macro F1-score), and section 5
   refits the best model on the training and validation sets and tests it once. Section 5 holds the hyperparameters
   reported in the paper, so it can be run without section 4.
3. `notebooks/External_validation.ipynb`: parts A and B download and harmonize the external cohorts (the archive already
   contains their output); part C scores the 35 models and compares the result with the archived values.

**What is deterministic.** The data split (seed 42, stratified by class), the scaling, the inference latent vectors
(z = z_mean + exp(0.5 z_log_var), as in CancerNet), and the final classifier fits with the reported hyperparameters
(`random_state` fixed) are deterministic. VAE training on a GPU and the Optuna searches (TPE sampler without a fixed seed,
10 parallel trials) are not bit-for-bit repeatable, so a new run gives slightly different weights or hyperparameters.
The archived weights, models and hyperparameters reproduce the reported numbers.

## Data sources

TCGA and CPTAC-3 data: NCI Genomic Data Commons (https://portal.gdc.cancer.gov). GEO cohorts: Gene Expression Omnibus
(https://www.ncbi.nlm.nih.gov/geo); accessions are listed in the paper and in the archive. DNA methylation features are the
CpG clusters of CancerNet (Gore and Azad, BMC Bioinformatics 2022).

## License

MIT (see `LICENSE`).
