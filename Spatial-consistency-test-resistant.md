`sct_resistant` is an alternative spatial consistency test (SCT) which is more resistant to outliers in the observations than `sct`.
The drawback is that `sct_resistant` is usually much slower than `sct`.

The vector with the _p_ observed values is `values` and their position vectors are given as `points` (latitude, longitude and elevation).
The user can specify which observations to check through the _p_-vector `obs_to_check` (_i_ th element: 1, check the _i_ th observation; 0, use the  _i_ th observation without checking it).

Analogously to `sct`, `sct_resistant` is applied in a moving window fashion across the domain. The algorithm identifies several _centroid_ observations and around each of them inner circles and outer circles are defined.
The procedure allows for a local adaptation of the SCT, since most of the parameters are location-dependent.

An important SCT component is the specification of a background, or first-guess for each observation.
The background values are computed taking into account all observations inside an outer circle.
Available options are:

* VerticalProfile. Estimate the background as a function of the observation elevations as done in the paper by Frei (2014). Optimized for temperature profiles in complex terrains.
* VerticalProfileTheilSen. Estimate the background as a function of the observation elevations with the Theil-Sen linear regression (Wilks (2019)). If compared to VerticalProfile, this option implements a method that is more resistant to outliers in the data.
* MeanOuterCircle. The background is constant and it is set to the mean value of the observations.
* MedianOuterCircle. The background is constant and it is set to the median value of the observations.
* External. The background values are given by the user.

Returned values are: the _p_-vector of the quality flags and diagnostics for the bad observations (the z-score, see the SCT-core algorithm reported in the following).

| flag | description |
|------|-------------|
| -999 | missing flag (observation not checked) |
| 0  | good observation |
| 1  | bad observation |
| 11 | isolated observation, it is the only observation inside the inner circle |
| 12 | isolated observation, less than `num_min_outer` observations inside outer circle |

`sct_resistant` requires the specification of two ranges of values around each observed value, namely: the range of _valid_ values (`values_minv`,`values_maxv`) and the range of _admissible_ values (`values_mina`,`values_maxa`).
Given an observation to be tested, the user is asked to quantify the minimum (_valid_ range) and maximum (_admissible_ range) uncertainty levels associated with an independent estimate of that observation. In this way, when in a predefined region the deviations between observations and independent estimates are within the range of _valid_ values, then we can directly judge all observations as good. On the other hand, when an observation deviates by more than the range of _admissible_ values from its independent estimate, then this would make us question the observed value.
The situation is illustrated in the [Figure](images/sct_crosssec.jpg) for the cross-section drawn in [Figure](images/sct_scheme.jpg).
An Example may clarify how to set the ranges. 
For temperature, the range of valid values could be ±1&deg;C around the observed values, because for each observation we accept that an independent estimate based on neighboring observations within this range is good _enough_. 
The range of admissible values could be set to ±20&deg;C, because an independent estimate outside this range would make the observations possibly a bad one.

Algorithm
---------

The main algorithm is (see the Figures as references):

* `num_iterations` specifies how many sweeps of all observations will be performed, each time learning from the previous iteration and testing only those observations that are left without a decision. 
  As a measure of precaution, during the first sweep, SCT-core is allowed to flag bad observations only.
  If no bad observations are found, then the procedure exits the loop immediately.
    * FOR all observations (i=1,...,p) DO
        * Assess if the i-th location is suitable as a centroid of the concentric outer and inner circles, having radii of `inner_radius` [m] and  `outer_radius` [m], respectively. A location is suitable as a centroid if the corresponding observation has not previously been flagged as either good or bad.
        * Select the subset of p\_out observations inside the outer circle, with p\_out greater or equal to `num_min_outer` and lesser or equal to `num_max`
        * Select the subset of p\_in observations inside the inner circle
        * Select the subset of p\_test observations inside the inner circle and not tested yet
        * Assess if the i-th location is isolated, that is when there are no other observations inside the inner circle OR p\_out < `num_min`. Observations from isolated locations can not be checked, because the distinction between RE and GE is deemed as not reliable and they get flagged with the codes 11 and 12.
        * Calculate the background over the p\_out observations (if it is not given beforehand as an input vector to the function)
        * Shortcut: if the observations and the backgrounds at all p\_test observations are close enough, then flag all p\_test observations as good. The condition is that the background at each location to test is within the corresponding range of valid values.
        * SCT-core: Perform SCT over the p\_test observations, considering the p\_out observations and based on the statistics collected on the p\_in observations, either flag the worst observation as bad or all of them as good ones.
* Perform two additional iterations of the previous loop.
    * First iteration, consider as centroids all the observations without a decision on their quality. This may happen when we reached `num_iterations` of the previous loop.
    * Second iteration, consider as centroids all the bad observations and make use of good observations only. A bad observation can be saved if it passes the final round.

SCT-core algorithm is:

* Estimate the correlations between errors at nearby locations by means of an analytical function. The calculations are based on adaptive (i.e. they vary over the domain) estimates of horizontal and vertical de-correlation length. The required inputs are: the `kth_closest_obs_horizontal_scale`, that is used to find the horizontal de-correlation length D as the average distance between the locations in the outer circle and their k-th closest observation location. D is constrained to lie in the predefined range of values delimited by `min_horizontal_scale` and `max_horizontal_scale`. The vertical de-correlation length is set to `vertical_scale`.
* FOR all p\_in observations (_i_ is the index over observations in the inner circle) DO
    * compute the i-th analysis and leave-one-out cross-validation (cv-) analysis using OI, which in turns uses the correlations obtained above
* collect the statistics of the variable _chi_ = square.root( (observation - analysis) * (observation - cv-analysis)) considering only those values when cv-analysis is within the range of admissible values.
* if the user chooses a basic version of the test (i.e. `basic` is set to true) THEN
    * _z_ = _chi_
* ELSE
    * compute the normalized deviations _z_ = ( _chi_ - median( _chi_ ) ) / interquartile_range( _chi_ ) for the observations to test
* if at least one of the p\_test observations to test has a _z_ value that is outside the specified thresholds (`tpos` and `tneg`) THEN
    * flag the observation with the worst _z_ as bad (NOTE: this is the score returned by `sct_resistant`)
* ELSE
    * flag all observations as good ones


 ![Image](images/sct_scheme.jpg)
 ![Image](images/sct_crosssec.jpg)


## Input parameters

Similar to spatial consistency test, but with some additional parameters.

| Parameter   | Type | Unit | Description |
| ----------- | ---- | ---- | ----------- |
| max_horizontal_scale | float | m | Maximum horizontal decorrelation length |
| kth_closest_obs_horizontal_scale | int | | Number of closest observations to consider in the adaptive estimation of the horizontal decorrelation length | 
| value_mina | vec | ou | 	Minimum admissible value |
| value_maxa | vec | ou | 	Maximum admissible value |
| value_minv | vec | ou | 	Minimum valid value |
| value_maxv | vec | ou | 	Maximum valid value | 

ou = Unit of the observation


## Example (R-code)

```R
# R code
obs_to_check <- rep(1, npoints)
background_values <- rep(0, npoints)
background_elab_type <- "MedianOuterCircle"
num_min_outer <- 3
num_max_outer <- 10
inner_radius <- 20000
outer_radius <- 50000
num_iterations <- 10
num_min_prof <- 1
min_elev_diff <- 100
min_horizontal_scale <- 250 
max_horizontal_scale <- 100000
kth_closest_obs_horizontal_scale <- 2
vertical_scale <- 200
tpos <- rep(1,N) * 16
tneg <- rep(1,N) * 16
eps2 <- rep(1,N) * 0.5
values_mina <- precip_obs - 20
values_maxa <- precip_obs + 20
values_minv <- precip_obs - 1
values_maxv <- precip_obs + 1
debug <- T
basic <- T
points <- Points(lats, lons, elevs)
res <- sct_resistant( points, precip_obs, obs_to_check, background_values, 
                      background_elab_type, num_min_outer, num_max_outer, 
                      inner_radius, outer_radius, num_iterations, num_min_prof, 
                      min_elev_diff, min_horizontal_scale, max_horizontal_scale, 
                      kth_closest_obs_horizontal_scale, vertical_scale, 
                      values_mina, values_maxa, values_minv, values_maxv, 
                      eps2, tpos, tneg, debug, basic)
# flags
print( res[[1]])
# scores
print( res[[2]])
```
