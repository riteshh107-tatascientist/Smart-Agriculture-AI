import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib
from utils.ui import apply_ui, close_ui
from utils.music import play_music

apply_ui()
play_music()
df = pd.read_csv(r"D:\Agriculture_price_prediction_AI\cleaned_crop_data.csv")

X = df[['STATE','Commodity','Market_Name','day','month','year','Min_Price','Max_Price']]
y = df['Modal_Price']

model = RandomForestRegressor(n_estimators=200)
model.fit(X,y)

joblib.dump(model,"model.pkl")
close_ui()