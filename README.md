# Final Project Programming
# Universitat Pompeu Fabra

# Group Members
- Francesc Ferrer  (upf-ff)      (https://github.com/upf-ff)
- Guillem Puig     (guillempuiig)(https://github.com/guillempuiig)
- Ibai Sosa        (Ibaiupf1498) (https://github.com/Ibaiupf1498)
- Gerard Peñaranda (GerardPA)    (https://github.com/GerardPA)

## Data from Inside Airbnb

Download these files and save them in `data/` with these names:

| Release | Local filename | Download |
| --- | --- | --- |
| Barcelona, June 24, 2026 | `barcelona-2026-06-24.csv.gz` | [June CSV](https://data.insideairbnb.com/spain/catalonia/barcelona/2026-06-24/data/listings.csv.gz) |
| Barcelona, September 17, 2026 | `barcelona-2026-09-17.csv.gz` | [September CSV](https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz) |

## How to run

 From the repository root:

 bash
conda env create -f environment.yml
conda activate final_project
pip install -e .
python main.py


   For Part 2, download both CSV files into `data/` using the filenames
   listed above. Open `notebooks/part2.ipynb` in VS Code, select the
   `final_project` kernel, and click **Run All**. This generates
   `reports/graph3.png`.

   The three-slide presentation is in `reports/presentation.pdf`.
   `
   