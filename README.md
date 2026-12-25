# Carbon nanotube sensor signal analysis

**English** · [Español](README.es.md)

I proposed a carbon nanotube resistive sensor for my final project in a physics course at UNAM. The lab supplied the materials and helped with preparation and experimental supervision. This repository focuses on the signal analysis I worked on in Python.

## When does a spike deserve a closer look?

A large reading can stand out on its own. The neighboring readings help distinguish a brief spike from a sustained change. This example adds six isolated spikes and random noise to a known signal with two gradual changes, so the filtered result can be checked against a reference.

![Synthetic signal with noisy readings in gray, filtered values in teal and flagged samples in orange.](synthetic_response.png)

The Hampel filter flagged all six injected spikes and two additional samples. After median smoothing, the root mean squared error fell from 0.02736 to 0.00648 in relative units. The two false positives illustrate why I would review flagged readings before discarding experimental observations.

[Explore the notebook](sensor_analysis.ipynb) · [Read the Python code](sensor_signal.py)

## Public scope

To protect the lab’s work, I separated the analysis method from the experimental record. The public example uses synthetic data and illustrative settings throughout. The laboratory report, measurements and fabrication details remain outside this repository. The metrics describe filter performance on simulated data and cannot establish device sensitivity.

## Reproduce the example

With Python 3.11 or 3.12, run these commands in the project directory to regenerate the plot and print both error estimates.

```bash
python -m pip install -r requirements.txt
python sensor_signal.py
```
