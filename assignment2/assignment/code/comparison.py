import numpy as np
import matplotlib.pyplot as plt

def plot_dog_vs_log():
    # by subtracting image we get difference of guassaisns
    # which can be used to approximate econd derivative filter
    data = np.load('log1d.npz')
    gauss50 = data['gauss50']  
    gauss53 = data['gauss53']  
    log50 = data['log50']      
    dog = gauss53 - gauss50
    plt.figure(figsize=(10, 8))

    plt.subplot(2, 1, 1)
    plt.plot(gauss50, label='Gaussian ($\sigma=50$)', color='blue', linestyle='--')
    plt.plot(gauss53, label='Gaussian ($\sigma=53$)', color='green')
    plt.legend()
    plt.grid(True)

    plt.subplot(2, 1, 2)
    
    plt.plot(log50, label='Exact LoG Filter ($\sigma=50$)', color='black', linewidth=2)
    scaling_factor = np.max(np.abs(log50)) / np.max(np.abs(dog))
    plt.plot(dog * scaling_factor, label='Scaled DoG ($G_{53} - G_{50}$)', color='red', linestyle='--')
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.savefig('report_4_2_comparison.png')
    plt.show()

if __name__ == "__main__":
    plot_dog_vs_log()