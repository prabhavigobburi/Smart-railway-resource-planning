import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error
import joblib

df = pd.read_csv("railway_data.csv")

le_source = LabelEncoder()
le_dest = LabelEncoder()

df["Source"] = le_source.fit_transform(df["Source"])
df["Destination"] = le_dest.fit_transform(df["Destination"])

X = df[
[
"Source",
"Destination",
"Hour",
"Weekend",
"Holiday",
"Delay_Minutes"
]
]

y = df["Passenger_Count"]

X_train,X_test,y_train,y_test = train_test_split(
X,y,test_size=0.2,random_state=42
)

model = RandomForestRegressor(
n_estimators=200,
max_depth=10,
random_state=42
)

model.fit(X_train,y_train)

pred = model.predict(X_test)

mae = mean_absolute_error(y_test,pred)

print("Model MAE:",mae)

joblib.dump(model,"demand_model.pkl")

print("Model Saved")