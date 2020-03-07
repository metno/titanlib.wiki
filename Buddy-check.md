Compares an observation against its neighbours (i.e. buddies) in a predefined square-box.

## Parameters

The neighbourhood box is specified by **radius**, which is the half-width of the box in meters.

A minimum number of observations (--n.buddy) is required to be available in the square-box and the range of elevations in the square-box must not exceed --dz.buddy metres.

A loop over several buddy-check -applied sequentially- could be set (--i.buddy specifies the number of iterations).

The buddy check compares the value obs of the centroid observation against the averaged value in the square-box avg . It is possible to assign priorities to the different providers (--prio.buddy). One positive value for each provider. The lower the number the more priority that provider gets. In the first round of the buddy check, high priority observations are not compared against lower priority observations. From the second round onwards, priorities are ignored.

In the case of temperature, elevation differences are taken into account because all observations are reported to the elevation of the centroid observation before averaging (by assuming a linear vertical profile of temperature with a lapse rate of -0.0065 degC/m as defined in the ICAO international standard atmosphere).

In the case of precipitation, the observed values are transformed with a Box-Cox transformation before undergoing the test. The parameter used in the Box-Cox transformation can be set with --boxcox.lambda (default 0.5).

The observation is flagged as suspect if the (absolute value of the) difference between obs and avg normalized by the standard deviation in the square-box is greater than a predefined threshold --thr.buddy.