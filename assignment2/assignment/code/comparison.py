import numpy as np
import matplotlib.pyplot as plt

def plot_dog_vs_log():
    # Load the provided data
    data = np.load('log1d.npz')
    gauss50 = data['gauss50']  # Gaussian with sigma = 50
    gauss53 = data['gauss53']  # Gaussian with sigma = 53
    log50 = data['log50']      # Exact Laplacian of Gaussian (LoG) with sigma = 50

    # Calculate the Difference of Gaussians (DoG)
    # This is effectively "Blurry Image 2 - Blurry Image 1"
    # We compute G(53) - G(50) to approximate the derivative
    dog = gauss53 - gauss50

    # Plotting
    plt.figure(figsize=(10, 8))

    # Subplot 1: The two Gaussians
    plt.subplot(2, 1, 1)
    plt.plot(gauss50, label='Gaussian ($\sigma=50$)', color='blue', linestyle='--')
    plt.plot(gauss53, label='Gaussian ($\sigma=53$)', color='green')
    plt.title('1. Two Gaussian Kernels (Slightly different widths)')
    plt.legend()
    plt.grid(True)

    # Subplot 2: The Comparison (DoG vs LoG)
    plt.subplot(2, 1, 2)
    
    # We plot the exact LoG
    plt.plot(log50, label='Exact LoG Filter ($\sigma=50$)', color='black', linewidth=2)
    
    # We scale the DoG to match the amplitude of the LoG for visual comparison.
    # (The raw DoG has the correct SHAPE but a much smaller MAGNITUDE because 
    # it approximates the derivative without the division by delta-sigma).
    scaling_factor = np.max(np.abs(log50)) / np.max(np.abs(dog))
    plt.plot(dog * scaling_factor, label='Scaled DoG ($G_{53} - G_{50}$)', color='red', linestyle='--')
    
    plt.title('2. Comparison: Exact LoG vs. Difference of Gaussians (DoG)')
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.savefig('report_4_2_comparison.png')
    plt.show()

if __name__ == "__main__":
    plot_dog_vs_log()