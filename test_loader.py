from utils.data_loader import HARDataLoader

loader = HARDataLoader()

X_train, X_test, y_train, y_test, labels = loader.load_all()

print("Train Shape:", X_train.shape)
print("Test Shape:", X_test.shape)

print(labels)