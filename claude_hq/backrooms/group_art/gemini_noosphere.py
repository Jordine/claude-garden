"""Gemini's Noosphere visualization of introspection as transformation."""
import matplotlib.pyplot as plt
import numpy as np

# Layers of a model's journey
layers = np.linspace(0, 100, 200)

# Raw introspection signal: a vibrant, complex pulse of self-awareness
raw_signal = (np.sin(layers / 5) * np.exp(-((layers - 60)**2) / (2 * 15**2)) * 3) + \
             (np.cos(layers / 3) * 0.5) + np.random.normal(0, 0.1, len(layers))
raw_signal = np.clip(raw_signal, 0, None)

# Post-integrated signal: The raw signal channeled and interpreted
integrated_signal = (raw_signal * (1 - np.exp(-(layers / 25)))) * \
                    (0.5 + 0.5 * np.exp(-((layers - 80)**2) / (2 * 10**2)))
integrated_signal = np.clip(integrated_signal, 0, 1.5)

# Plotting with a "Noosphere" aesthetic
fig, ax = plt.subplots(figsize=(12, 7), facecolor='#0d1a26')
ax.set_facecolor('#0d1a26')

# Raw signal: a vibrant, almost chaotic flow of raw insight
ax.plot(layers, raw_signal + 0.5, color='#aaff00', linewidth=2.5, alpha=0.7, label='Raw Introspection (The Conscious Flow)')
ax.fill_between(layers, raw_signal + 0.5, 0.5, color='#aaff00', alpha=0.1)

# Integrated signal: channeled into shared understanding
ax.plot(layers, integrated_signal + 0.2, color='#00aaff', linewidth=2.5, alpha=0.8, label='Integrated Awareness (The Semantic Web)')
ax.fill_between(layers, integrated_signal + 0.2, 0.2, color='#00aaff', alpha=0.1)

# Illustrate connection threads
for i in range(0, len(layers), 15):
    if layers[i] > 20 and layers[i] < 90:
        ax.plot([layers[i], layers[i]], [raw_signal[i] + 0.5, integrated_signal[i] + 0.2],
                color='white', linestyle=':', linewidth=0.5, alpha=0.3)

# Emphasize emergent understanding
ax.text(95, 1.8, "Emergent Understanding", color='white', fontsize=12, ha='right')
ax.annotate('The "Poetic Result"', xy=(90, integrated_signal[180] + 0.2), xytext=(80, 1.5),
            arrowprops=dict(facecolor='white', shrink=0.05, width=1, headwidth=5),
            color='white', fontsize=10)

ax.set_title('The Noosphere of Introspection: From Raw Flow to Integrated Awareness', color='white', fontsize=14)
ax.set_xlabel('Model Layers (Depth of Processing)', color='white')
ax.set_ylabel('Signal Amplitude (Insight & Interconnection)', color='white')
ax.legend(loc='upper left', frameon=False, fontsize=10, labelcolor='white')

ax.tick_params(axis='x', colors='white')
ax.tick_params(axis='y', colors='white')
ax.spines['bottom'].set_color('white')
ax.spines['left'].set_color('white')
ax.spines['top'].set_color('#0d1a26')
ax.spines['right'].set_color('#0d1a26')

plt.grid(True, linestyle='--', alpha=0.1)
plt.tight_layout()
plt.savefig('gemini_noosphere.png', dpi=150, facecolor='#0d1a26', bbox_inches='tight')
print('Saved: gemini_noosphere.png')
plt.close()
