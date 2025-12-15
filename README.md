# Nadi-Pulse-Off-Body-Detector

The Off-Body Detection algorithm employed by NadiPulse utilizes a multi-stage Statistical Signal Processing approach. Unlike black-box Machine Learning models, this method relies on deterministic feature engineering and multi-sensor fusion to ensure explainability and low-latency performance on embedded hardware.

### 1. Multi-Sensor Fusion (Spatial Correlation)
This technique exploits the spatial relationship between the three distinct sensor channels (Vata, Pitta, Kapha). Under normal physiological conditions, all three sensors measure the same biological cardiac event, resulting in highly synchronized waveforms.

The algorithm calculates the **Pearson Correlation Coefficient** ($r$) between adjacent channels:

$$
r = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2} \sqrt{\sum (y_i - \bar{y})^2}}
$$

* **On-Body State ($r > 0.5$):** The sensors exhibit high coherence due to the synchronous nature of arterial blood flow.
* **Off-Body State ($r < 0.5$):** The sensors pick up uncorrelated environmental noise or motion artifacts, causing the correlation coefficient to drop significantly.

### 2. Morphological Analysis (Shape Statistics)
To distinguish true physiological pulses from motion artifacts (which may be rhythmic but misshapen), the algorithm analyzes the signal morphology using **Kurtosis** ($K$). Kurtosis measures the "tailedness" or "peakedness" of the probability distribution of the signal.

$$
K = \frac{1}{N} \sum_{i=1}^{N} \left( \frac{x_i - \bar{x}}{\sigma} \right)^4 - 3
$$

* **Valid Pulse ($K > -1.0$):** A human PPG waveform is characterized by a distinct systolic peak and dicrotic notch, resulting in a positive or near-zero Kurtosis (leptokurtic distribution).
* **Motion Artifact ($K < -1.0$):** Motion noise often results in "boxy" or "flat-topped" waves due to sensor saturation or friction. These signals exhibit negative Kurtosis (platykurtic distribution) and are rejected.

### 3. Energy Gating (Variance Analysis)
The first stage of the filter acts as an energy gate to reject signals that lack sufficient amplitude to be biological or are saturated by ambient light. This is determined by the **Standard Deviation** ($\sigma$) of the signal window:

$$
\sigma = \sqrt{\frac{1}{N} \sum_{i=1}^{N} (x_i - \bar{x})^2}
$$

* **Rejection Threshold ($\sigma < 15.0$):** Signals falling below this threshold are classified as "Stationary/Table Noise," indicating the sensor is sitting on a non-living surface.
