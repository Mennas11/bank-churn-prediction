# bank-churn-prediction
Bank Customer Churn Prediction

Predicting which bank customers are likely to leave, so the bank can try to keep them.

Data

Kaggle competition: The Bank Churn Prediction Challenge

train.csv: 15,000 customers, with the target Exited (1 = left, 0 = stayed)
test.csv: 10,000 customers, without the target
No missing values in the training data
Imbalanced target: 79.5% stayed, 20.5% left

The data is synthetic, generated from a model trained on a real-world style bank churn dataset.

Approach
Explored the data
Removed identifier columns (id, CustomerId, Surname)
One-hot encoded Geography and Gender
Compared several models, using ROC-AUC because the classes are imbalanced
Tested new features (zero balance, balance/salary ratio, tenure/age). They did not improve the score, so they were dropped
Tuned LightGBM with randomized search (30 combinations, stratified 5-fold)
Results

Kaggle leaderboard score: 0.92

Tools: 
Python, pandas, scikit-learn, LightGBM, XGBoost, matplotlib, seaborn, SHAP

How to Run
Download the competition files from Kaggle
Open the notebook in Google Colab
Run the cells in order


## Power BI Dashboard

A 3-page dashboard built on the training data and the model's predictions for the test customers.

### Overview
![Overview](Overview.png)

### Customer Analysis
![Customer Analysis](Customer_Analysis.png)

### High Risk Customers
![High Risk Customers](High_Risk_Customers.png)

## Key Insights
- Germany has a much higher churn rate (43.6%) than Spain (15.9%) and France (15.2%).
- The 50s age group has the highest churn rate (74%).
- Customers with 2 products churn the least (4%). Those with 3 or 4 products churn at over 90%, although these groups are small.
- Out of 10,000 test customers, 1,195 are high risk (probability above 70%), 781 medium (40% to 70%) and 8,024 low.

🔗 **Live app:** [https://your-app.streamlit.app](https://bank-churn-prediction-xpdwy9uib6vnz9bj69vjr9.streamlit.app/)
