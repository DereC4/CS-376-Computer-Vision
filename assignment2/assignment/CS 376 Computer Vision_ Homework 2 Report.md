1.1 \-  
![][image1]

1.2 \-   
It is good for the patches to have zero mean because while raw pixel values are a measurement of light intensity, but we want to look for pattern matching in Computer Vision. Averaging the mean will make extremely bright areas be more similar to other areas that were less bright, but a match. Helps get better matching. 

1.3 \-   
The patches would be an issue if we changed the scale and position. If the object were rotated but still the same object, a rotated position would not match even though it should, due to patterns. Same if we scale out, a scaled out image with the initial patch still within it would not be a match due to differing pixels.

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADAAAAAQCAAAAAB1xaNtAAABv0lEQVR4Xk2SoWokQRCG+xXuDQ6We4JhTNyqdu1a9NKqXNEQypWahoV2KxoGIs7dmBATE9ZlTWBFZFRcVJ5g3Lm7qp6dTQpmGPF/9ddfNeZ0eri72+/3t5fyEYiZkJhAvijV8/t5qnWodXp6mqpZgRUhBMqHwgICIDgBzqLTmqYVaPoF2TFGyCUjYfQeSRy0r5Z6TNMK3H53YEY/HhiE4CSqOoh4kKpXQFprCQBUSqboOcvbeQhJtEmBlL4AEVprGxApF+0dvfOYfx/7kJpUAWGrebsAVwdE1Lj+poM/rx+fP4RQQPU62QqotpUMEoHLwXbufp6fi9l8B4bBLFvd2eaws7aQWAjjysd8jI6CDTpPrSEMmt5czrbTDPJYwFzIbe1x/vcMDijZXjvXKVkNk8xytRZaquv0zBHK4/w+elkVpH5jGyFWKYVklrM1hwboTmN++XuMv7ZcmAcFUgjiFDSLZLjuSCN08hPlMo5jdDFnwNKEoe+DbSNp6AYsoVsGyuPIfouZKHNUoUC9itXInL6uoAad/BqyVY7WO4cHlhaLQRW17a1mWG5w0f/UuyHFG1kUojC9EDJVrWKz2YT6H6OnVjZL19IkAAAAAElFTkSuQmCC>