"""Offline analysis of a dimensionless, fully synthetic sensor signal."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def simulate(seed=42):
    """Generate two known events and six isolated disturbances."""
    rng = np.random.default_rng(seed)
    t = np.arange(600)
    target = 1 + 0.24 * np.exp(-0.5 * ((t - 185) / 26)**2)
    target -= 0.16 * np.exp(-0.5 * ((t - 420) / 36)**2)
    observed = target + rng.normal(0, 0.016, t.size)
    observed[[40, 132, 223, 340, 468, 556]] += [0.22, -0.19, 0.2, -0.21, 0.25, -0.22]
    return pd.DataFrame({'target': target, 'raw': observed})


def analyze(data):
    """Replace local outliers, then smooth and estimate a baseline."""
    frame = data.copy()
    raw = frame.raw
    windows = raw.rolling(13, center=True, min_periods=5)
    center = windows.median()
    mad = windows.apply(lambda a: np.median(abs(a - np.median(a))), raw=True)
    frame['flag'] = (raw - center).abs() > 4 * 1.4826 * mad.clip(lower=1e-9)
    frame['filtered'] = raw.mask(frame.flag, center).rolling(
        9, center=True, min_periods=1
    ).median()
    baseline = frame.filtered.iloc[:80].median()
    frame['normalized'] = frame.filtered / baseline
    return frame


def errors(frame):
    return {key: float(np.sqrt(np.mean((frame[key] - frame.target)**2)))
            for key in ('raw', 'filtered')}


def plot(frame):
    fig, ax = plt.subplots(figsize=(10, 4.6), layout='constrained')
    ax.plot(frame.raw, color='#94a9bd', lw=1, label='Raw')
    ax.plot(frame.filtered, color='#007877', lw=2.4, label='Filtered')
    ax.plot(frame.target, color='#172d49', lw=1.5, ls='--', label='Known signal')
    ax.scatter(frame.index[frame.flag], frame.raw[frame.flag], s=28,
               color='#c45123', label='Flagged', zorder=4)
    ax.set(xlabel='Sample index', ylabel='Relative resistance', xlim=(0, 599))
    ax.set_title('Synthetic data  /  Datos simulados', loc='left', weight='bold', pad=14)
    ax.grid(axis='y', alpha=.18)
    ax.spines[['top', 'right']].set_visible(False)
    ax.legend(ncol=4, frameon=False, loc='upper center', fontsize=9)
    ax.set_ylim(.54, 1.47)
    return fig


if __name__ == '__main__':
    frame = analyze(simulate())
    print(errors(frame))
    plot(frame).savefig('synthetic_response.png', dpi=145, metadata={'Software': None})
