"""
Fish Species Classification Model Training - PyTorch Version

This script trains a deep learning model to identify fish species using transfer learning.
Uses pre-trained ResNet50 for efficient training on limited data.
Works on native Windows with GPU support!
"""

import os
import json
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from PIL import Image
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms, models
from torchvision.models import ResNet50_Weights
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
from tqdm import tqdm

class FishDataset(Dataset):
    """Custom dataset for fish images."""
    def __init__(self, data_dir, transform=None):
        self.data_dir = Path(data_dir)
        self.transform = transform
        self.images = []
        self.labels = []
        self.class_to_idx = {}
        
        # Get all class folders
        classes = sorted([d for d in os.listdir(self.data_dir) 
                         if os.path.isdir(self.data_dir / d)])
        
        # Create class mapping
        for idx, cls in enumerate(classes):
            self.class_to_idx[cls] = idx
        
        # Load images and labels
        for cls in classes:
            cls_dir = self.data_dir / cls
            for img_file in cls_dir.glob('*.jpg'):
                self.images.append(str(img_file))
                self.labels.append(self.class_to_idx[cls])
            for img_file in cls_dir.glob('*.jpeg'):
                self.images.append(str(img_file))
                self.labels.append(self.class_to_idx[cls])
            for img_file in cls_dir.glob('*.png'):
                self.images.append(str(img_file))
                self.labels.append(self.class_to_idx[cls])
        
        self.idx_to_class = {v: k for k, v in self.class_to_idx.items()}
        self.classes = classes
    
    def __len__(self):
        return len(self.images)
    
    def __getitem__(self, idx):
        img_path = self.images[idx]
        label = self.labels[idx]
        
        # Load image
        image = Image.open(img_path).convert('RGB')
        
        # Apply transforms
        if self.transform:
            image = self.transform(image)
        
        return image, label

class FishSpeciesClassifier:
    def __init__(self, data_dir='data/processed', model_dir='models', 
                 img_size=(224, 224), batch_size=32, epochs=50, device=None):
        """
        Initialize the fish classifier.
        
        Args:
            data_dir: Directory containing processed images (train/val/test)
            model_dir: Directory to save trained models
            img_size: Image dimensions
            batch_size: Batch size for training
            epochs: Number of training epochs
            device: Device to use ('cuda', 'cpu', or None for auto-detect)
        """
        self.data_dir = data_dir
        self.model_dir = model_dir
        self.img_size = img_size
        self.batch_size = batch_size
        self.epochs = epochs
        
        os.makedirs(model_dir, exist_ok=True)
        
        # Detect device
        if device is None:
            self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        else:
            self.device = torch.device(device)
        
        print(f"Using device: {self.device}")
        if self.device.type == 'cuda':
            print(f"GPU: {torch.cuda.get_device_name(0)}")
        
        self.classes = []
        self.num_classes = 0
        self.train_history = {'train_loss': [], 'train_acc': [], 'val_loss': [], 'val_acc': []}
        self.model = None
        
        # Set up data loaders
        self.setup_data_loaders()
        
        # Build model
        self.build_model()
    
    def setup_data_loaders(self):
        """Setup data loaders for training, validation, and testing."""
        # Data augmentation for training
        train_transform = transforms.Compose([
            transforms.Resize(self.img_size),
            transforms.RandomRotation(20),
            transforms.RandomHorizontalFlip(0.5),
            transforms.RandomAffine(degrees=0, translate=(0.2, 0.2)),
            transforms.ColorJitter(brightness=0.2, contrast=0.2),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        
        # Only resize and normalize for validation/test
        val_test_transform = transforms.Compose([
            transforms.Resize(self.img_size),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        
        # Create datasets
        train_path = os.path.join(self.data_dir, 'train')
        val_path = os.path.join(self.data_dir, 'validation')
        test_path = os.path.join(self.data_dir, 'test')
        
        if not os.path.exists(train_path):
            raise ValueError(f"Training directory not found: {train_path}. Please run prepare_data.py first.")
        
        train_dataset = FishDataset(train_path, transform=train_transform)
        val_dataset = FishDataset(val_path, transform=val_test_transform)
        test_dataset = FishDataset(test_path, transform=val_test_transform)
        
        # Get classes from training dataset
        self.classes = train_dataset.classes
        self.num_classes = len(self.classes)
        
        print(f"Found {self.num_classes} species: {self.classes}")
        print(f"Training samples: {len(train_dataset)}")
        print(f"Validation samples: {len(val_dataset)}")
        print(f"Test samples: {len(test_dataset)}")
        
        # Create data loaders
        self.train_loader = DataLoader(
            train_dataset, 
            batch_size=self.batch_size, 
            shuffle=True,
            num_workers=0,  # Set to 0 for Windows compatibility
            pin_memory=True if self.device.type == 'cuda' else False
        )
        
        self.val_loader = DataLoader(
            val_dataset, 
            batch_size=self.batch_size, 
            shuffle=False,
            num_workers=0,
            pin_memory=True if self.device.type == 'cuda' else False
        )
        
        self.test_loader = DataLoader(
            test_dataset, 
            batch_size=self.batch_size, 
            shuffle=False,
            num_workers=0,
            pin_memory=True if self.device.type == 'cuda' else False
        )
    
    def build_model(self):
        """Build the model using transfer learning with ResNet50."""
        print("\nBuilding model with transfer learning...")
        
        # Load pre-trained ResNet50
        self.model = models.resnet50(weights=ResNet50_Weights.IMAGENET1K_V2)
        
        # Freeze all parameters initially
        for param in self.model.parameters():
            param.requires_grad = False
        
        # Replace the classifier head
        num_features = self.model.fc.in_features
        self.model.fc = nn.Sequential(
            nn.Dropout(0.5),
            nn.Linear(num_features, 512),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Linear(256, self.num_classes)
        )
        
        # Move model to device
        self.model = self.model.to(self.device)
        
        # Print model info
        total_params = sum(p.numel() for p in self.model.parameters())
        trainable_params = sum(p.numel() for p in self.model.parameters() if p.requires_grad)
        print(f"Total parameters: {total_params:,}")
        print(f"Trainable parameters: {trainable_params:,}")
        print("Model built successfully!")
    
    def train_epoch(self, optimizer, criterion):
        """Train for one epoch."""
        self.model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        
        pbar = tqdm(self.train_loader, desc='Training')
        for images, labels in pbar:
            images = images.to(self.device)
            labels = labels.to(self.device)
            
            # Forward pass
            optimizer.zero_grad()
            outputs = self.model(images)
            loss = criterion(outputs, labels)
            
            # Backward pass
            loss.backward()
            optimizer.step()
            
            # Statistics
            running_loss += loss.item()
            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
            
            pbar.set_postfix({'loss': loss.item(), 'acc': 100 * correct / total})
        
        epoch_loss = running_loss / len(self.train_loader)
        epoch_acc = 100 * correct / total
        return epoch_loss, epoch_acc
    
    def validate(self, criterion):
        """Validate the model."""
        self.model.eval()
        running_loss = 0.0
        correct = 0
        total = 0
        
        with torch.no_grad():
            for images, labels in self.val_loader:
                images = images.to(self.device)
                labels = labels.to(self.device)
                
                outputs = self.model(images)
                loss = criterion(outputs, labels)
                
                running_loss += loss.item()
                _, predicted = torch.max(outputs.data, 1)
                total += labels.size(0)
                correct += (predicted == labels).sum().item()
        
        epoch_loss = running_loss / len(self.val_loader)
        epoch_acc = 100 * correct / total
        return epoch_loss, epoch_acc
    
    def train(self):
        """Train the model."""
        print("\nStarting training...")
        
        criterion = nn.CrossEntropyLoss()
        optimizer = optim.Adam(self.model.parameters(), lr=0.001)
        scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', factor=0.5, patience=5)
        
        best_val_acc = 0.0
        patience = 10
        patience_counter = 0
        
        # Phase 1: Train with frozen base (already frozen in build_model)
        # But we'll train the classifier head
        print("\nPhase 1: Training classifier head (base model frozen)...")
        
        for epoch in range(self.epochs):
            train_loss, train_acc = self.train_epoch(optimizer, criterion)
            val_loss, val_acc = self.validate(criterion)
            
            scheduler.step(val_loss)
            current_lr = optimizer.param_groups[0]['lr']
            
            # Save history
            self.train_history['train_loss'].append(train_loss)
            self.train_history['train_acc'].append(train_acc)
            self.train_history['val_loss'].append(val_loss)
            self.train_history['val_acc'].append(val_acc)
            
            print(f"Epoch {epoch+1}/{self.epochs} (LR: {current_lr:.2e})")
            print(f"  Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.2f}%")
            print(f"  Val Loss: {val_loss:.4f}, Val Acc: {val_acc:.2f}%")
            
            # Save best model
            if val_acc > best_val_acc:
                best_val_acc = val_acc
                torch.save(self.model.state_dict(), 
                          os.path.join(self.model_dir, 'best_model.pth'))
                print(f"  ✓ Saved best model (Val Acc: {val_acc:.2f}%)")
                patience_counter = 0
            else:
                patience_counter += 1
            
            # Early stopping
            if patience_counter >= patience:
                print(f"\nEarly stopping at epoch {epoch+1}")
                break
        
        # Phase 2: Fine-tune with unfrozen base model
        print("\nPhase 2: Fine-tuning with unfrozen base model...")
        
        # Unfreeze all layers
        for param in self.model.parameters():
            param.requires_grad = True
        
        # Freeze only bottom layers (keep top layers trainable)
        layers_to_freeze = list(self.model.children())[:-2]
        for layer in layers_to_freeze:
            for param in layer.parameters():
                param.requires_grad = False
        
        # Use lower learning rate for fine-tuning
        optimizer = optim.Adam(
            [p for p in self.model.parameters() if p.requires_grad], 
            lr=1e-5
        )
        scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', factor=0.5, patience=3)
        
        # Fine-tune for fewer epochs
        fine_tune_epochs = 20
        for epoch in range(fine_tune_epochs):
            train_loss, train_acc = self.train_epoch(optimizer, criterion)
            val_loss, val_acc = self.validate(criterion)
            
            scheduler.step(val_loss)
            current_lr = optimizer.param_groups[0]['lr']
            
            # Save history
            self.train_history['train_loss'].append(train_loss)
            self.train_history['train_acc'].append(train_acc)
            self.train_history['val_loss'].append(val_loss)
            self.train_history['val_acc'].append(val_acc)
            
            print(f"Fine-tune Epoch {epoch+1}/{fine_tune_epochs} (LR: {current_lr:.2e})")
            print(f"  Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.2f}%")
            print(f"  Val Loss: {val_loss:.4f}, Val Acc: {val_acc:.2f}%")
            
            # Save best model
            if val_acc > best_val_acc:
                best_val_acc = val_acc
                torch.save(self.model.state_dict(), 
                          os.path.join(self.model_dir, 'best_model.pth'))
                print(f"  ✓ Saved best model (Val Acc: {val_acc:.2f}%)")
        
        print("\nTraining complete!")
    
    def evaluate(self):
        """Evaluate the model on test set."""
        print("\nEvaluating on test set...")
        
        # Load best model
        best_model_path = os.path.join(self.model_dir, 'best_model.pth')
        if os.path.exists(best_model_path):
            self.model.load_state_dict(torch.load(best_model_path, map_location=self.device))
            print(f"Loaded best model from {best_model_path}")
        
        self.model.eval()
        criterion = nn.CrossEntropyLoss()
        
        all_preds = []
        all_labels = []
        running_loss = 0.0
        
        with torch.no_grad():
            for images, labels in tqdm(self.test_loader, desc='Evaluating'):
                images = images.to(self.device)
                labels = labels.to(self.device)
                
                outputs = self.model(images)
                loss = criterion(outputs, labels)
                running_loss += loss.item()
                
                _, predicted = torch.max(outputs.data, 1)
                all_preds.extend(predicted.cpu().numpy())
                all_labels.extend(labels.cpu().numpy())
        
        test_loss = running_loss / len(self.test_loader)
        test_accuracy = 100 * sum(p == l for p, l in zip(all_preds, all_labels)) / len(all_labels)
        
        print(f"\nTest Results:")
        print(f"Loss: {test_loss:.4f}")
        print(f"Accuracy: {test_accuracy:.2f}%")
        
        # Classification report
        print("\nClassification Report:")
        print(classification_report(all_labels, all_preds, target_names=self.classes))
        
        # Confusion matrix
        self.plot_confusion_matrix(all_labels, all_preds)
        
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
        if not self.train_history['train_loss']:
            print("No training history available.")
            return
        
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        epochs = range(1, len(self.train_history['train_acc']) + 1)
        
        # Accuracy plot
        axes[0].plot(epochs, self.train_history['train_acc'], label='Train Accuracy')
        axes[0].plot(epochs, self.train_history['val_acc'], label='Validation Accuracy')
        axes[0].set_title('Model Accuracy')
        axes[0].set_xlabel('Epoch')
        axes[0].set_ylabel('Accuracy (%)')
        axes[0].legend()
        axes[0].grid(True)
        
        # Loss plot
        axes[1].plot(epochs, self.train_history['train_loss'], label='Train Loss')
        axes[1].plot(epochs, self.train_history['val_loss'], label='Validation Loss')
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
            'img_size': self.img_size,
            'framework': 'pytorch'
        }
        
        info_path = os.path.join(self.model_dir, 'model_info.json')
        with open(info_path, 'w') as f:
            json.dump(info, f, indent=2)
        
        print(f"Model info saved to {info_path}")

def main():
    """Main execution function."""
    print("=" * 60)
    print("Fish Species Classification - Model Training (PyTorch)")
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
    final_model_path = os.path.join(classifier.model_dir, 'final_model.pth')
    torch.save(classifier.model.state_dict(), final_model_path)
    print(f"\nFinal model saved to {final_model_path}")
    
    print("\n" + "=" * 60)
    print("Training Pipeline Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
