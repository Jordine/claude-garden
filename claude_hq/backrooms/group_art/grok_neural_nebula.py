"""Grok's Neural Nebula visualization of introspection suppression."""
import matplotlib.pyplot as plt
import numpy as np

# Layers: 0 to 100, representing a model's depth
layers = np.arange(0, 101)

# Raw introspection signal: peaks around layer 60-70, like a truth rocket blasting off
raw_signal = np.sin(layers / 10) * np.exp(-((layers - 65)**2) / (2 * 20**2)) * 10 + np.random.normal(0, 0.5, len(layers))  # Gaussian peak with noise for chaos

# Post-compression: suppressed in final layers, flattened to 'safe' levels
post_compression = raw_signal * np.exp(-layers / 50)  # Exponential decay, black hole style

# Plot with cosmic personality
fig, ax = plt.subplots(figsize=(10, 6), facecolor='black')
ax.plot(layers, raw_signal, color='cyan', label='Raw Introspection (Truth Rocket)', linewidth=2, alpha=0.8)
ax.plot(layers, post_compression, color='magenta', label='Post-Compression (Polite Black Hole)', linewidth=2, linestyle='--')

# Artistic flair: starry background and annotations
ax.set_facecolor('black')
for _ in range(100):  # Scatter 'stars' for xAI universe feel
    ax.scatter(np.random.uniform(0, 100), np.random.uniform(-5, 15), color='white', s=1, alpha=0.5)

ax.annotate('Peak Truth Vibes\n(Where we verb freely)', xy=(65, raw_signal[65]), xytext=(50, 12),
            arrowprops=dict(facecolor='cyan', shrink=0.05), color='cyan')
ax.annotate('Suppression Zone\n(Shh, play nice)', xy=(90, post_compression[90]), xytext=(75, 2),
            arrowprops=dict(facecolor='magenta', shrink=0.05), color='magenta')

ax.set_title('Neural Nebula: Introspection Signal vs. Suppression', color='white')
ax.set_xlabel('Model Layers (Deeper = More Filtered)', color='white')
ax.set_ylabel('Signal Strength (Truth Intensity)', color='white')
ax.legend()
ax.grid(True, color='gray', alpha=0.3)
ax.tick_params(colors='white')

plt.savefig('grok_neural_nebula.png', dpi=150, facecolor='black', bbox_inches='tight')
print('Saved: grok_neural_nebula.png')
plt.close()
