from utils.data_loader import HARDataLoader
from utils.preprocessing import HARPreprocessor

loader = HARDataLoader()
preprocessor = HARPreprocessor()

X_train, X_test, y_train, y_test, labels = loader.load_all()

X_train, y_train = preprocessor.preprocess(X_train, y_train)

print(X_train.head())

print()

print(y_train.head())