Similar to buddy check, except the check is done for a particular threshold. All observations are converted to yes/no values of exceeding this threshold.

Compares an observation against its neighbours (i.e. buddies) in a predefined square-box. 

The neighbourhood box is specified by `radius` [m], which is the half-width of the box in meters. A minimum number of observations (`buddies_min`) is required to be available in the square-box and the range of elevations in the square-box must not exceed `diff_elev_max` metres. The number of iterations is set by `num_iterations`. The buddy check compares the value obs of the centroid observation against the averaged value in the square-box. In the case of temperature, elevation differences should be taken into account because all observations are reported to the elevation of the centroid observation before averaging. A linear vertical rate of change of temperature can be set by `elev_gradient`. A recommended value is `elev_gradient=-0.0065` &deg;C/m as defined in the ICAO international standard atmosphere).

The observation is flagged as suspect if the (absolute value of the) difference between obs and avg normalized by the standard deviation in the square-box is greater than a predefined `threshold`.

## Example

```python
radius = np.full(len(lats), 5000)
num_min = np.full(len(lats), 5)
event_threshold = 0.2
threshold = 2
max_elev_diff = 200
elev_gradient = -0.0065
min_std = 1
num_iterations = 5
flags = gridpp.buddy_event_check(lats, lons, elevs, precip_obs, radius, num_min,
            event_threshold, threshold, max_elev_diff, elev_gradient, min_std, num_iterations)
```

## Parameters

The neighbourhood box is specified by `radius`, which is the half-width of the box in meters.

A minimum number of observations (`buddies_min`) is required to be available in the square-box and the range of elevations in the square-box must not exceed `diff_elev_max` metres.

The threshold to test against is set by `event_thresholds`.