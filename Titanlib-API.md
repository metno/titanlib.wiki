## API reference

The specifications of the titanlib functions in C++ can be found at https://metno.github.io/titanlib/.

## Overview

Functions have different signatures, but in general have the following inputs:

- station data: **latitude**, **longitude**, **elevation**
- observations: **values**
- parameters for test: e.g. **radius**, **threshold**
- outputs: **flags**

As an example, consider the isolation check:

```
points = Points(lats, lons, elevs)
flags = buddy_check(points, observations, [parameters])
```

## Station metadata

Station metadata is encapulated in a `Points` object. Pass in equally sized vectors with latitude, longitude, and elevation to initialize the object. Latitude and longitude are in decimal degrees, and use negative values for South and West values. Elevations are in meters.

For gridded observation sets, the grid needs to be serialised into a vector of points.

## Observation values

Observations are represented by a vector of the same size as the lat/lon/elevation inputs in the points object.

## Parameters

Parameters can either be scalars or vectors. If they are scalar, the single value is valid for all observations. If the parameter is a vector, then it can either be of length (in which case the value is broadcast to all observations) or of the same length as the observations. In the latter case the parameters can vary from station to station. This is common if the set of observations come from different data sources with different characteristics.

## Return values

Each function returns a vector of flags, where a value of 0 means the observation passed the test and a value of 1 meaning it was flagged. The size of the output is the same as the number of stations in the input.