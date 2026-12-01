# SchemeSaathi Dataset Directory

Place your Kaggle dataset here.

### Target Kaggle Dataset:
**"MyScheme India — 4,670+ Government Welfare Schemes"**
- URL: https://www.kaggle.com/datasets/elchemist/myscheme-india-4670-govt-welfare-schemes

### Setup Instructions:
1. Download the dataset archive from the Kaggle URL above.
2. Extract the CSV file.
3. Rename the extracted file to `schemes.csv` and place it in this directory (`nlp-service/data/schemes.csv`).
4. Restart the NLP service or call `POST http://localhost:5000/api/nlp/reload` to immediately index all 4,670+ schemes into the TF-IDF search engine.

If no file is manually added, the system automatically runs using the verified seed dataset of real Indian Central and State Government Welfare Schemes (`schemes.csv`).
