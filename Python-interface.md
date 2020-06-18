After installing the package, titanlib can be loaded with `import titanlib`. There are no submodules in titanlib, so all functions are accessed with `titanlib.<function>`. Read the [[header file documentation|https://tnipen.github.io/titanlib/namespacegridpp.html]] to see available functions. All functions available in the C++ library are also made available in python, with the same function signature. For example, the C++ function:
```c++
vec2 neighbourhood (const vec2 &input, int radius, Statistic statistic)
```
can be used in python as follows:

```python
>>> import gridpp
>>> import numpy as np
>>> gridpp.neighbourhood(np.array([[1,2,3],[4,5,6],[7,8,9]]), 1, gridpp.Mean)
>>> array([3. , 3.5, 4. ],
...       [4.5, 5. , 5.5],
...       [6. , 6.5, 7. ]], dtype=float32)
```

## Input data types

The SWIG interface does type checking and casting when required, and the following types can be used:

C++ type  | Python types |
:-----|:------ |
`float` | Any scalar |
`int` | Any scalar |
`vec` | 1D `np.array`, list, tuple |
`vec2` | 2D `np.array`, list of lists, tuple of tuples |
`vec3` | 3D `np.array`, list of list of lists, tuple of tuple of tuples |
`ivec` | 1D `np.array`, list, tuple |
`Statistic` | One of `gridpp.Min`, `gridpp.Mean`, `gridpp.Median`, `gridpp.Max`, `gridpp.Std`, `gridpp.Variance`, `gridpp.Sum` |

**For best performance, use numpy arrays** since these already store their data sequentially in C. Using tuples or lists incurr decent a conversion penality. Also, numpy arrays with dtypes of float32 and int32 are ideal, since then no conversion from (for example) double is made.

All python vectors are automatically converted to C++ floats when passed to C++ functions that expect floats. Python vectors are automatically converted to C++ ints when passed to C++ functions that expect ints. This means you can pass numpy arrays of any numeric dtype, such as float32, float64, int32.

## Output data types
All C++ functions will numpy arrays either of dtype float32 or int32 depending on the output type on the C++ side.

## Setup for examples

To get ready for the examples in the next sections, run the code below to set up necessary variables (you will also need the [[test datasets|Data-for-testing]]). This retrieves air temperature and precipitation from the observation, analysis, and forecast files as well as metadata about the grids.

```python
import gridpp
import netCDF4
import numpy as np

# Input data
with netCDF4.Dataset('analysis.nc', 'r') as file:
    ilats = file.variables['latitude'][:]
    ilons = file.variables['longitude'][:]
    igrid = gridpp.Grid(ilats, ilons)
    temp_analysis = np.moveaxis(np.squeeze(file.variables['air_temperature_2m'][:]), 0, 2)
    precip_analysis = np.moveaxis(np.squeeze(file.variables['air_temperature_2m'][:]), 0, 2)

with netCDF4.Dataset('forecast.nc', 'r') as file:
    temp_forecast = np.squeeze(file.variables['air_temperature_2m'][:])
    precip_forecast = np.squeeze(file.variables['air_temperature_2m'][:])

# Output grid
with netCDF4.Dataset('output.nc', 'r') as file:
    olats = file.variables['latitude'][:]
    olons = file.variables['longitude'][:]
    ogrid = gridpp.Grid(olats, olons)

# Observations
with netCDF4.Dataset('obs.nc', 'r') as file:
    plats = file.variables['latitude'][:]
    plons = file.variables['longitude'][:]
    points = gridpp.Points(plats, plons)
    temp_obs = file.variables['air_temperature_2m'][:]
    precip_obs = file.variables['precipitation_amount'][:]
```