Similar to buddy check, except the check is done for a particular threshold. All observations are converted to yes/no values of exceeding this threshold.

## Parameters

The neighbourhood box is specified by `radius`, which is the half-width of the box in meters.

A minimum number of observations (`buddies_min`) is required to be available in the square-box and the range of elevations in the square-box must not exceed `diff_elev_max` metres.

The threshold to test against is set by `event_thresholds`.