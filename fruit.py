import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Load dataset
data = pd.read_csv("fruit.csv")

X = data.iloc[:, :-1]
y = data.iloc[:, -1]

for split in [0.1, 0.3]:

    print("\nSplit:",
          int((1-split)*100),
          "-",
          int(split*100))

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=split
    )

    for k in [3, 5, 7]:

        for metric in [
            'euclidean',
            'manhattan'
        ]:

            model = KNeighborsClassifier(
                n_neighbors=k,
                metric=metric
            )

            model.fit(
                X_train,
                y_train
            )

            print(
                "K =", k,
                "|",
                metric,
                "| Accuracy =",
                model.score(
                    X_test,
                    y_test
                )
            )