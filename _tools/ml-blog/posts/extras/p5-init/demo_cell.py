class GlorotNetwork(MultiClassNetwork):

    def init_weights(self, n_features, n_classes):
        r1 = np.sqrt(6 / (n_features + self.units))   # W1의 범위 ±r1
        r2 = np.sqrt(6 / (self.units + n_classes))    # W2의 범위 ±r2
        self.w1 = np.random.uniform(-r1, r1, (n_features, self.units))
        self.b1 = np.zeros(self.units)
        self.w2 = np.random.uniform(-r2, r2, (self.units, n_classes))
        self.b2 = np.zeros(n_classes)

fc_glorot = GlorotNetwork(units=100, batch_size=32, learning_rate=0.01)
fc_glorot.fit(x_train, y_train_encoded,
              x_val=x_val, y_val=y_val_encoded, epochs=40)
print()
print(fc_glorot.score(x_val, y_val_encoded))
