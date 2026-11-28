# Multi-omics cancer classification with VAE latent representations and classical classifiers

Notebooks for the paper *Multi-Omics Cancer Detection and Classification using Machine Learning* (Vashishth and Azad).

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

## Data split, hyperparameters and predictions

| Path | Contents |
|---|---|
| `data/train_val_test_ids.json` | TCGA sample identifiers and classes of the training (6,187), validation (2,063) and test (2,063) sets used by every model |
| `results/per_sample_predictions_tcga_test.csv` | Predicted class of every TCGA test sample for each of the 35 models |
| `results/per_sample_predictions_cptac3_993.csv`, `results/per_sample_predictions_cptac3_490.csv` | Predicted class of every scored CPTAC-3 tumor for each of the 35 models (all 993 tumors and the balanced subset of 490) |

The selected hyperparameters of each classifier are in section 5 of its notebook. The input data are public: download
them from the sources below and set the locations in `config.py`.

## Installation

Tested with Python 3.12 on Ubuntu Linux with an NVIDIA GeForce RTX 4080 SUPER (16 GB) GPU and 64 GB RAM.

```bash
git clone https://github.com/K-Vashishth/Multi_Omics_Cancer_Classification_using_ML.git
cd Multi_Omics_Cancer_Classification_using_ML
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

A CUDA GPU is needed to train the VAEs in reasonable time (about 8 min per 200 epochs for the RNA VAE on the GPU above)
and is used by the XGBoost notebooks (`device="cuda"`, CuPy arrays). On a CPU, remove the `device` argument and the
`cp.asarray` lines in the XGBoost notebooks.

## Running

1. `notebooks/1_VAE/VAE_DNA.ipynb`, `VAE_RNA.ipynb`, `VAE_miRNA.ipynb`: train the three single-omics VAEs (training runs
   only when the weights file does not exist, so with existing weights the notebooks evaluate those models)
   and evaluate their classification heads. The four early-fusion notebooks do the same for the early-fusion VAEs.
2. `notebooks/2_classifiers/`: in each notebook, sections 1-3 compute the latent vectors, section 4 runs the Optuna search
   (100 trials, 10-fold cross-validation on the combined training and validation sets, macro F1-score), and section 5
   refits the best model on the training and validation sets and tests it once. Section 5 holds the hyperparameters
   reported in the paper, so it can be run without section 4.
3. `notebooks/External_validation.ipynb`: parts A and B download and harmonize the external cohorts ; part C scores the 35 models.

**What is deterministic.** The data split (seed 42, stratified by class), the scaling, the inference latent vectors
(z = z_mean + exp(0.5 z_log_var), as in CancerNet), and the final classifier fits with the reported hyperparameters
(`random_state` fixed) are deterministic. VAE training on a GPU and the Optuna searches (TPE sampler without a fixed seed,
10 parallel trials) are not bit-for-bit repeatable, so a new run gives slightly different weights or hyperparameters.
The per-sample predictions in `results/` are those of the models reported in the paper.

## Data sources

TCGA and CPTAC-3 data: NCI Genomic Data Commons (https://portal.gdc.cancer.gov). GEO cohorts: Gene Expression Omnibus
(https://www.ncbi.nlm.nih.gov/geo); accessions are listed in the paper. DNA methylation features are the
CpG clusters of CancerNet (Gore and Azad, BMC Bioinformatics 2022).
