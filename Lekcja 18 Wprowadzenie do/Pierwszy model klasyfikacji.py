from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

data=load_iris(); X_train,X_test,y_train,y_test=train_test_split(data.data,data.target,test_size=.2,random_state=42,stratify=data.target)
model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000,random_state=42)); model.fit(X_train,y_train)
pred=model.predict(X_test); print('Test accuracy:',accuracy_score(y_test,pred)); print('Summary: stratified Iris split and training-only scaling in a pipeline.')
