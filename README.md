# 🏠 Pakistan House Price Prediction

A machine learning project that estimates the asking price of a house in Lahore, Karachi, Islamabad or Peshawar from its size, number of rooms and area. It comes with a small Streamlit app where you pick a city and society, enter the size in Marla, Kanal or square yards, and get a price in crore or lakh.

## Results

I trained four models on about 19,000 cleaned Zameen.com listings from 2022 and tested them on 3,890 houses they had never seen.

| Model | Average error | Average error (%) | R² (log price) |
|---|---|---|---|
| Baseline: city price per sq ft × area | 103 lakh | 32.5% | 0.83 |
| Linear Regression | 99 lakh | 28.7% | 0.86 |
| Random Forest (Grid Search, 5-fold CV) | 69 lakh | 18.3% | 0.93 |
| Gradient Boosting | 69 lakh | 18.4% | 0.93 |

The two tree models did about the same. The app uses Gradient Boosting because the saved model is 0.7 MB, while the tuned Random Forest is about 25 MB.

![Model comparison](images/model_comparison.png)

## What's in the notebook

Most of the work went into cleaning. I kept houses for sale only and turned sizes like "10 Marla", "1 Kanal" and "200 Sq. Yd." into square feet. About 6,000 listings were duplicates, and some had 0 bedrooms or bathrooms, so those went. I also dropped the most extreme 1% of prices per square foot, because many of them looked like typos.

Then come the charts: how prices are spread, price per square foot in each city, area against price, and the priciest areas of Lahore.

The models get six inputs: area, bedrooms, bathrooms, latitude, longitude and city. Prices are very skewed, so the models predict the log of the price. I compared a simple baseline, Linear Regression, a Random Forest tuned with Grid Search and 5-fold cross-validation, and Gradient Boosting, using MAE, RMSE, MAPE and R².

The final model and a table of area coordinates are saved in `models/` for the app.

![Most expensive areas in Lahore](images/lahore_top_areas.png)

## How to run it

```bash
git clone https://github.com/kiranmuzaffar/Pakistan-House-Price-Prediction.git
cd Pakistan-House-Price-Prediction
pip install -r requirements.txt

python prepare_data.py      # downloads the data into data/
streamlit run app.py        # opens the app in your browser
```

The trained model is already in `models/`, so the app works without re-running the notebook. To retrain, run `house_price_prediction.ipynb` from top to bottom.

## Project structure

```text
Pakistan-House-Price-Prediction/
├── house_price_prediction.ipynb   # cleaning, charts, models
├── app.py                         # Streamlit app
├── prepare_data.py                # downloads and prepares the dataset
├── models/
│   ├── house_price_model.joblib   # trained Gradient Boosting model
│   └── locations.csv              # average coordinates of each area
├── images/                        # charts used in this README
└── requirements.txt
```

## Limitations

- These are asking prices from 2022, not final sale prices, and the market has moved since then.
- Islamabad (487 houses) and Peshawar (87 houses) have far fewer listings than Lahore, so predictions there are rougher.
- Location is given to the model as the average coordinates of a society, so two houses in different blocks of the same society look the same to it.

## Tech used

Python, pandas, NumPy, scikit-learn, Matplotlib, Seaborn, Streamlit

## Credits

- Data: [Zameen.com 2022 property dataset](https://github.com/huzefakhan/Realstate-Data-set-2022-Zameen.com) by huzefakhan, scraped from Zameen.com.
- The idea came from [Karachi House Price Prediction](https://github.com/ali-bin-kashif/machine-learning-house-price-prediction) by ali-bin-kashif. This version uses a different dataset, covers four cities and was written from scratch.

## Author

**Kiran Shehzadi**

GitHub: [@kiranmuzaffar](https://github.com/kiranmuzaffar)
