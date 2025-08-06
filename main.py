import tensorflow as tf
import numpy as np
from PIL import Image
from sklearn.model_selection import train_test_split

# Define the image size
IMAGE_SIZE = 64
CHANNELS = 3

# Define the number of classes (diseases)
NUM_CLASSES = 3

# Create a simple CNN model
def create_model():
    model = tf.keras.models.Sequential([
        tf.keras.layers.Conv2D(32, (3, 3), activation='relu', input_shape=(IMAGE_SIZE, IMAGE_SIZE, CHANNELS)),
        tf.keras.layers.MaxPooling2D((2, 2)),
        tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
        tf.keras.layers.MaxPooling2D((2, 2)),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(128, activation='relu'),
        tf.keras.layers.Dense(NUM_CLASSES, activation='softmax')
    ])
    model.compile(optimizer='adam',
                  loss='categorical_crossentropy',
                  metrics=['accuracy'])
    return model

# Generate synthetic data
def generate_data(num_samples=100):
    images = []
    labels = []
    for i in range(num_samples):
        # Create a random image
        img = np.random.randint(0, 256, size=(IMAGE_SIZE, IMAGE_SIZE, CHANNELS), dtype=np.uint8)
        img = Image.fromarray(img)
        img = np.array(img) / 255.0  # Normalize
        images.append(img)

        # Assign a random label
        label = np.random.randint(0, NUM_CLASSES)
        labels.append(label)

    images = np.array(images)
    labels = np.array(labels)
    labels = tf.keras.utils.to_categorical(labels, num_classes=NUM_CLASSES)  # One-hot encode

    return images, labels

# Main function
def main():
    # Generate synthetic data
    images, labels = generate_data()

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(images, labels, test_size=0.2, random_state=42)

    # Create the model
    model = create_model()

    # Train the model
    model.fit(X_train, y_train, epochs=10, batch_size=32, validation_data=(X_test, y_test))

    # Evaluate the model
    loss, accuracy = model.evaluate(X_test, y_test)
    print('Test accuracy:', accuracy)

if __name__ == "__main__":
    main()