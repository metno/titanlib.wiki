import numpy as np
import titanlib
import matplotlib.pylab as mpl

times = np.arange(0, 86400, 600) / 3600 # Hours
values = np.sin(times / 24 * 15)
a = 0.4
b = 0.5
k1 = k2 = 1/a
corrected_values = titanlib.lag_reduction_filter(times, values, a, b, k1, k2)

mpl.plot(times, values, label="Raw measurements")
mpl.plot(times, corrected_values, label="Corrected measurements")
mpl.xlabel("Time (hours)")
mpl.ylabel("Air temperature (C)")
mpl.legend()
mpl.savefig("../images/lrf.png")
