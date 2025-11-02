"""
Fish Species Classification Model Training

This script trains a deep learning model to identify fish species using transfer learning.
Uses pre-trained models (ResNet50) for efficient training on limited data.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from PIL import Image
from tensorflow import keras
from tensorflow.keras import layers, models
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns

class FishSpeciesClassifier:
    def __init__(self, data_dir='data/processed', model_dir='models', 
                 img_size=(224, 224), batch_size=32, epochs=50):
        """
        Initialize the fish classifier.
        
        Args:
            data_dir: Directory containing processed images (train/val/test)
            model_dir: Directory to save trained models
            img_size: Image dimensions
            batch_size: Batch size for training
            epochs: Number of training epochs
        """
        self.data_dir = data_dir
        self.model_dir = model_dir
        self.img_size = img_size
        self.batch_size = batch_size
        self.epochs = epochs
        
        os.makedirs(model_dir, exist_ok=True)
        self.classes = []
        self.num_classes = 0
        self.history = None
        self.model = None
        self.base_model = None
        
        # Set up data generators
        self.setup_data_generators()
        
        # Build model
        self.build_model()
    
    def setup_data_generators(self):
        """Setup image data generators for training, validation, and testing."""
        # Data augmentation for training set
        train_datagen = ImageDataGenerator(
            rescale=1./255,
            rotation_range=20,
            width_shift_range=0.2,
            height_shift_range=0.2,
            horizontal_flip=True,
            zoom_range=0.2,
            shear_range=0.2,
            fill_mode='nearest'
        )
        
        # Only rescaling for validation and test sets
        val_test_datagen = ImageDataGenerator(rescale=1./255)
        
        # Get class names from directory structure
        train_path = os.path.join(self.data_dir, 'train')
        self.classes = sorted([d for d in os.listdir(train_path) 
                              if os.path.isdir(os.path.join(train_path, d))])
        self.num_classes = len(self.classes)
        
        if self.num_classes == 0:
            raise ValueError("No classes found in training data. Please run prepare_data.py first.")
        
        print(f"Found {self.num_classes} species: {self.classes}")
        
        # Create generators
        self.train_generator = train_datagen.flow_from_directory(
            os.path.join(self.data_dir, 'train'),
            target_size=self.img_size,
            batch_size=self.batch_size,
            class_mode='categorical',
            shuffle=True
        )
        
        self.validation_generator = val_test_datagen.flow_from_directory(
            os.path.join(self.data_dir, 'validation'),
            target_size=self.img_size,
            batch_size=self.batch_size,
            class_mode='categorical',
            shuffle=False
        )
        
        self.test_generator = val_test_datagen.flow_from_directory(
            os.path.join(self.data_dir, 'test'),
            target_size=self.img_size,
            batch_size=self.batch_size,
            class_mode='categorical',
            shuffle=False
        )
        
        print(f"Training samples: {self.train_generator.samples}")
        print(f"Validation samples: {self.validation_generator.samples}")
        print(f"Test samples: {self.test_generator.samples}")
    
    def build_model(self):
        """Build the model using transfer learning with ResNet50."""
        print("\nBuilding model with transfer learning...")
        
        # Load pre-trained ResNet50 (excluding top layers)
        self.base_model = ResNet50(
            weights='imagenet',
            include_top=False,
            input_shape=(*self.img_size, 3)
        )
        
        # Freeze the base model initially
        self.base_model.trainable = False
        
        # Build the full model
        inputs = keras.Input(shape=(*self.img_size, 3))
        x = self.base_model(inputs, training=False)
        
        # Add global average pooling
        x = layers.GlobalAveragePooling2D()(x)
        
        # Add dropout for regularization
        x = layers.Dropout(0.5)(x)
        
        # Add dense layers
        x = layers.Dense(512, activation='relu')(x)
        x = layers.Dropout(0.3)(x)
        x = layers.Dense(256, activation='relu')(x)
        
        # Output layer
        outputs = layers.Dense(self.num_classes, activation='softmax')(x)
        
        self.model = keras.Model(inputs, outputs)
        
        print("Model architecture:")
        self.model.summary()
    
    def compile_model(self):
        """Compile the model with optimizer and loss function."""
        self.model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=0.001),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        print("Model compiled successfully.")
    
    def train(self):
        """Train the model with callbacks."""
        self.compile_model()
        
        # Callbacks
        checkpoint_callback = ModelCheckpoint(
            os.path.join(self.model_dir, 'best_model.h5'),
            monitor='val_accuracy',
            save_best_only=True,
            mode='max',
            verbose=1
        )
        
        early_stopping = EarlyStopping(
            monitor='val_loss',
            patience=10,
            restore_best_weights=True,
            verbose=1
        )
        
        reduce_lr = ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=5,
            min_lr=1e-7,
            verbose=1
        )
        
        print("\nStarting training...")
        
        # Phase 1: Train with frozen base model
        self.history = self.model.fit(
            self.train_generator,
            epochs=self.epochs,
            validation_data=self.validation_generator,
            callbacks=[checkpoint_callback, early_stopping, reduce_lr],
            verbose=1
        )
        
        # Phase 2: Fine-tune with unfrozen base model (optional, for better accuracy)
        print("\nFine-tuning with unfrozen base model...")
        self.base_model.trainable = True
        
        # Fine-tune only top layers
        for layer in self.base_model.layers[:-20]:
            layer.trainable = False
        
        # Recompile with lower learning rate
        self.model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=1e-5),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        # Fine-tune without callbacks (just use current model)
        fine_tune_history = self.model.fit(
            self.train_generator,
            epochs=20,  # Fewer epochs for fine-tuning
            validation_data=self.validation_generator,
            callbacks=[reduce_lr],  # Only learning rate, no checkpoint
            verbose=1
        )
        
        print("\nTraining complete!")
    
    def evaluate(self):
        """Evaluate the model on test set."""
        print("\nEvaluating on test set...")
        
        # Don't load weights - just use the current trained model
        # (because fine-tuning changed the architecture)
        
        # Evaluate
        test_loss, test_accuracy = self.model.evaluate(
            self.test_generator,
            verbose=1
        )
        
        print(f"\nTest Results:")
        print(f"Loss: {test_loss:.4f}")
        print(f"Top-1 Accuracy: {test_accuracy:.4f}")
        
        # Detailed classification report
        predictions = self.model.predict(self.test_generator)
        y_pred = np.argmax(predictions, axis=1)
        y_true = self.test_generator.classes
        
        print("\nClassification Report:")
        print(classification_report(y_true, y_pred, target_names=self.classes))
        
        # Confusion matrix
        self.plot_confusion_matrix(y_true, y_pred)
        
        return test_accuracy
    
    def plot_confusion_matrix(self, y_true, y_pred):
        """Plot and save confusion matrix."""
        cm = confusion_matrix(y_true, y_pred)
        
        plt.figure(figsize=(12, 10))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                   xticklabels=self.classes, yticklabels=self.classes)
        plt.title('Confusion Matrix')
        plt.ylabel('True Label')
        plt.xlabel('Predicted Label')
        plt.tight_layout()
        plt.savefig(os.path.join(self.model_dir, 'confusion_matrix.png'))
        plt.close()
        print("\nConfusion matrix saved to models/confusion_matrix.png")
    
    def plot_training_history(self):
        """Plot and save training history."""
        if self.history is None:
            print("No training history available.")
            return
        
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        # Accuracy plot
        axes[0].plot(self.history.history['accuracy'], label='Train Accuracy')
        axes[0].plot(self.history.history['val_accuracy'], label='Validation Accuracy')
        axes[0].set_title('Model Accuracy')
        axes[0].set_xlabel('Epoch')
        axes[0].set_ylabel('Accuracy')
        axes[0].legend()
        axes[0].grid(True)
        
        # Loss plot
        axes[1].plot(self.history.history['loss'], label='Train Loss')
        axes[1].plot(self.history.history['val_loss'], label='Validation Loss')
        axes[1].set_title('Model Loss')
        axes[1].set_xlabel('Epoch')
        axes[1].set_ylabel('Loss')
        axes[1].legend()
        axes[1].grid(True)
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.model_dir, 'training_history.png'))
        plt.close()
        print("Training history saved to models/training_history.png")
    
    def save_model_info(self):
        """Save model metadata and class mappings."""
        info = {
            'classes': self.classes,
            'num_classes': self.num_classes,
            'img_size': self.img_size
        }
        
        import json
        info_path = os.path.join(self.model_dir, 'model_info.json')
        with open(info_path, 'w') as f:
            json.dump(info, f, indent=2)
        
        print(f"Model info saved to {info_path}")

def main():
    """Main execution function."""
    print("=" * 60)
    print("Fish Species Classification - Model Training")
    print("=" * 60)
    
    # Initialize classifier
    classifier = FishSpeciesClassifier(
        data_dir='data/processed',
        model_dir='models',
        img_size=(224, 224),
        batch_size=32,
        epochs=50
    )
    
    # Train model
    classifier.train()
    
    # Evaluate model
    classifier.evaluate()
    
    # Plot results
    classifier.plot_training_history()
    
    # Save model info
    classifier.save_model_info()
    
    # Save final model
    classifier.model.save(os.path.join(classifier.model_dir, 'final_model.h5'))
    print(f"\nFinal model saved to {classifier.model_dir}/final_model.h5")
    
    print("\n" + "=" * 60)
    print("Training Pipeline Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()

