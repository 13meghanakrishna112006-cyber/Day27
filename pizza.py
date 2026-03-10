from sklearn.tree import DecisionTreeRegressor

# Features
X = [
    [8,1],
    [8,3],
    [12,1],
    [12,4],
    [16,2]
]

# Target (numeric value)
y = [10,13,18,22.5,28]

model = DecisionTreeRegressor()
model.fit(X,y)

prediction = model.predict([[12,2]])
print("Predicted price:", prediction)