#!/usr/bin/env python
# coding: utf-8

"""
CS 376 Homework 4: Cell Detection with CNN

In this assignment, you will implement and train a Convolutional Neural Network (CNN) 
in PyTorch to detect cells in microscopy images at pixel level. The training will use pseudo-labels 
generated from blob detection, and evaluation will be against ground truth.

=== HOW TO RUN ===
Training: python cell_detection.py --training --train_folder DATA/train --val_folder DATA/val
Evaluation: python cell_detection.py --model_path DATA/checkpoints/cell_detection_model.pth --val_folder DATA/val

=== FOLDER STRUCTURE ===
DATA/train/cells, DATA/train/dots
DATA/val/cells, DATA/val/dots, DATA/val/gt, DATA/val/pred, DATA/val/results
DATA/checkpoints

=== OUTPUTS ===
- Model: DATA/checkpoints/cell_detection_model.pth
- Coordinates: DATA/val/gt/*.txt, DATA/val/pred/*.txt (x y format)
- Metrics: evaluation_results.txt
"""

import time
import os
import glob
import time
import argparse
from typing import Dict, List, Tuple, Optional, Union
from tqdm import tqdm

# Third-party imports
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend to avoid warnings
import matplotlib.pyplot as plt
import cv2
from PIL import Image

import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
from torchsummary import summary

# Local imports
from blob_detection import gaussian_filter, find_maxima_modified
from common import read_img, visualize_maxima

if torch.cuda.is_available():
    print("Using the GPU. You are good to go!")
    device = 'cuda'
else:
    print("Using the CPU. Overall speed may be slowed down")
    device = 'cpu'

class CellDetectionNetwork(nn.Module):
    """CNN for cell detection with U-Net architecture"""
    def __init__(self):
        super().__init__()
        
        ##############################################################################
        # TODO: Design your own network, define layers here.                          #
        # Your solution should contain convolutional layers for cell detection.        #
        # The output should be a 2D map (H x W) where each pixel indicates           #
        # whether it's a cell (1) or not (0).                                        #
        # Refer to PyTorch documentations of torch.nn to pick your layers.           #
        # (https://pytorch.org/docs/stable/nn.html)                                  #
        # Some common choices: Linear, Conv2d, ReLU, MaxPool2d, AvgPool2d, Dropout   #
        # If you have many layers, use nn.Sequential() to simplify your code         #
        ##############################################################################
        
        # TODO: Implement your CNN architecture here
        
        pass  # Remove this when you implement your network
    
    def forward(self, x):
        ##############################################################################
        # TODO: Implement the forward pass through your network                       #
        # Input: x is a batch of images of shape (batch_size, 1, H, W)              #
        # Output: should be of shape (batch_size, 1, H, W) with values 0-1          #
        ##############################################################################
        
        # TODO: Implement forward pass
        
        pass  # Remove this when you implement your forward pass


def load_and_save_ground_truth(val_folder, save_dir="gt"):
    """Extract ground truth coordinates from dot images and save to text files"""
    dots_path = os.path.join(val_folder, 'dots')
    output_dir = os.path.join(val_folder, save_dir)
    print(f"Loading ground truth from: {dots_path}")
    print(f"Saving ground truth coordinates to: {output_dir}")
    
    # Get all dots images
    dots_images = glob.glob(os.path.join(dots_path, '*.png'))
    dots_images.sort()
    
    if not dots_images:
        print(f"Warning: No dots images found in {dots_path}")
        return
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    for dots_img_path in tqdm(dots_images, desc="Processing ground truth"):
        # Read dots image
        dots_img = read_img(dots_img_path)
        img_name = os.path.basename(dots_img_path).replace('dots', 'cell')
        
        # Handle RGB ground truth images
        if len(dots_img.shape) == 3:
            dots_img = np.mean(dots_img, axis=2)  # Convert RGB to grayscale
        
        gt_map_np = dots_img / 255.0 if dots_img.max() > 1 else dots_img
        gt_centers_np = np.where(gt_map_np > 0)  # Count all positive dot pixels
        
        # Convert to list of (y, x) coordinates
        if len(gt_centers_np[0]) > 0:
            gt_centers = [(int(gt_centers_np[0][i]), int(gt_centers_np[1][i])) for i in range(len(gt_centers_np[0]))]
        else:
            gt_centers = []
        
        # Save ground truth coordinates to text file
        gt_file = os.path.join(output_dir, f'{img_name.replace(".png", ".txt")}')
        with open(gt_file, 'w') as f:
            for y, x in gt_centers:
                f.write(f"{x} {y}\n")
    
    print(f"Processed and saved ground truth for {len(dots_images)} images")

def data_loaders(train_path, val_path):
    """Create data loaders with automatic pseudo-label generation"""
    ##############################################################################
    # TODO: Create data loaders for training and validation                       #
    # 1. Get paths to training cell images and validation dot images              #
    # 2. Generate pseudo-labels for training and validation data                  #
    # 3. Create and return DataLoader objects                                     #
    ##############################################################################

    # TODO: Your implementation here
    
    
    return None, None  # return trainloader, valloader


def train(model, trainloader, valloader, num_epoch=5):
    """Train CNN with Focal Loss and save checkpoint"""
    print("Start training...")
    
    ##############################################################################
    # TODO: Implement the training loop                                           #
    # 1. Define loss function                                                     #
    # 2. Define optimizer                                                         #
    # 3. Implement training loop with forward pass, loss calculation,             #
    #    backpropagation, and optimization                                        #
    # 4. You can add add validation loop to monitor performance                   #
    # 5. Save the trained model checkpoint                                        #
    ##############################################################################
    
    # TODO: Your implementation here
    
    # You can use this to save the trained model
    # model_save_path = os.path.join('DATA', 'checkpoints', 'cell_detection_model.pth')
    # os.makedirs(os.path.dirname(model_save_path), exist_ok=True)
    # torch.save({
    #     'model_state_dict': model.state_dict(),
    #     'num_epochs': num_epoch,
    #     'batch_size': 8,
    # }, model_save_path)
    # print(f"Model saved to {model_save_path}")


def evaluate_only(model_path, valloader, val_folder, save_dir='pred'):
    """Evaluate model and save predicted coordinates to text files
    
    Args:
        model_path: Path to saved model checkpoint
        valloader: Validation data loader
        val_folder: Path to validation folder
        save_dir: Directory name for saving predictions (default: 'pred')
    """
    ##############################################################################
    # TODO: Implement model evaluation and prediction saving                     #
    # 1. Create save_dir inside val_folder to store prediction text files        #
    # 2. Load trained model from checkpoint using model_path                     #
    # 3. Set model to evaluation mode                                            #
    # 4. For each image in valloader:                                            #
    #    - Run model inference to get prediction map                             #
    #    - Save coordinates to text file:                                        #
    #      - Format: "x y" (one coordinate pair per line)                        #
    #      - Save as: val_folder/save_dir/image_name.txt                         #
    #      - Coordinates should be integers                                      #
    ##############################################################################
    pass

def load_coordinates_from_txt(file_path):
    """Load x,y coordinates from text file"""
    coordinates = []
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):  # Skip empty lines and comments
                    try:
                        x, y = map(int, line.split())
                        coordinates.append((y, x))  # Return as (y, x) to match our format
                    except ValueError:
                        continue
    return coordinates


def visualize_results_from_text(val_folder, output_dir):
    """Create visualizations from saved coordinate text files

    Args:
        val_folder: Path to validation folder
        output_dir: Directory to save visualizations
    """

    print("Creating visualizations from saved coordinates...")
    
    # Get list of image files to process
    cells_path = os.path.join(val_folder, 'cells')
    image_files = [f for f in os.listdir(cells_path) if f.endswith('.png')]
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    for img_name in tqdm(image_files, desc="Creating visualizations"):
        original_img_path = os.path.join(cells_path, img_name)
        gt_file_path = os.path.join(val_folder, 'gt', f'{img_name.replace(".png", ".txt")}')
        pred_file_path = os.path.join(val_folder, 'pred', f'{img_name.replace(".png", ".txt")}')
        
        if not os.path.exists(gt_file_path) or not os.path.exists(pred_file_path):
            print(f"Skipping {img_name}: missing GT or prediction file")
            continue
            
        # Load coordinates from text files
        gt_centers = load_coordinates_from_txt(gt_file_path)
        pred_centers = load_coordinates_from_txt(pred_file_path)
        
        # Read original image
        original_img = read_img(original_img_path, greyscale=False)
        original_img_rgb = original_img.copy() / 255.0
        
        # Create copies for drawing - ensure they're in 0-255 range for OpenCV
        if original_img_rgb.max() <= 1.0:
            # If normalized (0-1), convert to 0-255 for OpenCV
            vis_img = (original_img_rgb * 255).astype(np.uint8).copy()
            gt_only_img = (original_img_rgb * 255).astype(np.uint8).copy()
            pred_only_img = (original_img_rgb * 255).astype(np.uint8).copy()
        else:
            # If already in 0-255 range, use as is
            vis_img = original_img_rgb.astype(np.uint8).copy()
            gt_only_img = original_img_rgb.astype(np.uint8).copy()
            pred_only_img = original_img_rgb.astype(np.uint8).copy()
        
        # Draw dots (small filled circles) for ground truth and predictions
        for y, x in gt_centers:
            cv2.circle(vis_img, (int(x), int(y)), 3, (0, 255, 0), -1)  # green dot
            cv2.circle(gt_only_img, (int(x), int(y)), 3, (0, 255, 0), -1)  # green dot
            
        for y, x in pred_centers:
            cv2.circle(vis_img, (int(x), int(y)), 3, (255, 0, 0), -1)   # red dot
            cv2.circle(pred_only_img, (int(x), int(y)), 3, (255, 0, 0), -1)   # red dot
        
        # Figure - show original, GT dots, predicted dots, and comparison
        # Normalize to 0-1 range for matplotlib imshow
        fig, axes = plt.subplots(2, 2, figsize=(12, 12))
        axes[0,0].imshow(original_img_rgb, vmin=0, vmax=1); axes[0,0].set_title('Original Image'); axes[0,0].axis('off')
        axes[0,1].imshow(gt_only_img/255.0, vmin=0, vmax=1); axes[0,1].set_title(f'Ground Truth Dots ({len(gt_centers)} cells)'); axes[0,1].axis('off')
        axes[1,0].imshow(pred_only_img/255.0, vmin=0, vmax=1); axes[1,0].set_title(f'Predicted Dots ({len(pred_centers)} cells)'); axes[1,0].axis('off')
        axes[1,1].imshow(vis_img/255.0, vmin=0, vmax=1); axes[1,1].set_title('GT (Green) vs Pred (Red)'); axes[1,1].axis('off')
        
        plt.tight_layout()
        out_path = os.path.join(output_dir, f'{img_name.replace(".png", "_detection.png")}')
        plt.savefig(out_path, dpi=150, bbox_inches='tight')
        plt.close()
    
    print(f"Created visualizations for {len(image_files)} images")


def calculate_metrics_from_files(gt_dir, pred_dir, output_path):
    from scipy.optimize import linear_sum_assignment

    """Calculate precision, recall, F1-score from coordinate text files"""
    threshold = 15.0
    BIG_M = 1e6  # large penalty for pairs beyond threshold

    metrics = {}
    total_tp = total_fp = total_fn = 0
    total_gt_cells = total_pred_cells = 0

    gt_files = sorted([f for f in os.listdir(gt_dir) if f.endswith('.txt')])
    print(f"Found {len(gt_files)} ground truth files to evaluate")

    for file_name in gt_files:
        gt_path = os.path.join(gt_dir, file_name)
        pred_path = os.path.join(pred_dir, file_name)

        if not os.path.exists(pred_path):
            print(f"Warning: No prediction file found for {file_name}")
            continue

        gt_centers = load_coordinates_from_txt(gt_path)   # expects list/array of (y, x)
        pred_centers = load_coordinates_from_txt(pred_path)

        gt_arr = np.asarray(gt_centers, dtype=float)
        pr_arr = np.asarray(pred_centers, dtype=float)

        n_gt = len(gt_arr)
        n_pr = len(pr_arr)
        total_gt_cells += n_gt
        total_pred_cells += n_pr

        if n_gt == 0 and n_pr == 0:
            continue
        if n_gt == 0:
            # everything predicted is FP
            total_fp += n_pr
            continue
        if n_pr == 0:
            # everything GT is FN
            total_fn += n_gt
            continue

        # Pairwise Euclidean distances: D[i, j] = dist(GT_i, PR_j)
        # gt: (n_gt, 2), pr: (n_pr, 2) with (y, x)
        D = np.sqrt(((gt_arr[:, None, :] - pr_arr[None, :, :]) ** 2).sum(axis=2))  # (n_gt, n_pr)

        # Build cost matrix; penalize pairs beyond threshold
        C = D.copy()
        C[C >= threshold] = BIG_M

        # Hungarian (works with rectangular matrices; returns min(n_gt, n_pr) assignments)
        row_ind, col_ind = linear_sum_assignment(C)

        # Count true positives only for pairs within threshold
        assigned_dists = D[row_ind, col_ind]
        tp = int(np.sum(assigned_dists < threshold))
        fn = n_gt - tp
        fp = n_pr - tp

        total_tp += tp
        total_fn += fn
        total_fp += fp

    precision = total_tp / (total_tp + total_fp) if (total_tp + total_fp) else 0.0
    recall    = total_tp / (total_tp + total_fn) if (total_tp + total_fn) else 0.0
    f1        = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0

    metrics.update({
        "TP": total_tp,
        "FP": total_fp,
        "FN": total_fn,
        "Precision": precision,
        "Recall": recall,
        "F1": f1,
        "Total_GT_Cells": total_gt_cells,
        "Total_Pred_Cells": total_pred_cells,
    })

    with open(output_path, 'w') as f:
        f.write("=== Cell Detection Evaluation Results ===\n")
        f.write(f"Threshold distance: {threshold} pixels\n")
        f.write("-" * 50 + "\n")
        for k, v in metrics.items():
            f.write(f"{k}: {v:.4f}\n" if isinstance(v, float) else f"{k}: {v}\n")

    print(f"Evaluation results saved to {output_path}")
    print(f"Final Metrics - Precision: {precision:.4f}, Recall: {recall:.4f}, F1: {f1:.4f}")
    return metrics


def main():
    """
    Main function orchestrating the complete cell detection pipeline
    
    Args:
        --training: Enable training mode
        --model_path: Path to pre-trained model
        --train_folder: Training data path (default: DATA/train)
        --val_folder: Validation data path (default: DATA/val)
    
    Pipeline: Data loaders → Training (optional) → GT processing → Evaluation → Visualization → Metrics
    """
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Cell Detection CNN Training and Evaluation')
    parser.add_argument('--model_path', type=str, default="DATA/checkpoints/cell_detection_model.pth", 
                       help='Path to pre-trained model for evaluation only')
    parser.add_argument('--training', action='store_true',
                       help='Run training only')
    parser.add_argument('--val_folder', type=str, default='DATA/val',
                       help='Path to validation images folder')
    parser.add_argument('--train_folder', type=str, default='DATA/train',
                       help='Path to training images folder')
    
    args = parser.parse_args()

    trainloader, valloader = data_loaders(args.train_folder, args.val_folder)
    
    if args.training:
        model = CellDetectionNetwork().to(device)
        train(model, trainloader, valloader, num_epoch=5)
        
    # Run model evaluation and save predictions
    print("\nRunning model evaluation...")
    evaluate_only(args.model_path, valloader, args.val_folder, save_dir="pred")

    ## example of how to save ground truth coordinates from dots folder
    load_and_save_ground_truth(args.val_folder, save_dir="gt")
    
    # Create visualizations from saved text files
    output_dir = os.path.join(args.val_folder, 'results')
    visualize_results_from_text(args.val_folder, output_dir)
    
    # Calculate metrics from saved text files
    print("\nCalculating final metrics from saved results...")
    calculate_metrics_from_files(os.path.join(args.val_folder, 'gt'), os.path.join(args.val_folder, 'pred'), os.path.join(args.val_folder, 'results', 'evaluation_results.txt'))

if __name__ == "__main__":
    main()
