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
Run the cells in order and upload the CSV files when asked
