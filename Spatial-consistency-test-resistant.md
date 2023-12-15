The `sct_resistant` function offers a more outlier-resistant spatial consistency test (SCT) compared to the standard `sct`, though it typically operates at a slower pace.

In this method, the _p_ observed values are represented by a _p_-vector, `values`, and their geographical positions by points (latitude, longitude, and elevation). Users can select which observations to analyze using the `obs_to_check` vector, where a '1' indicates checking the corresponding observation and a '0' signifies using it without verification.

Like `sct`, `sct_resistant` employs a moving window approach across the area of interest. It identifies several 'centroid' observations, around which inner and outer circles are established. This approach allows for localized customization of the SCT, with many parameters being dependent on location.

An important aspect of SCT is determining a background or a preliminary guess for each observation. This is achieved by considering all observations within an outer circle, with several options available:

* VerticalProfile. Estimates the background based on observation elevations, optimized for temperature profiles in complex terrains, as detailed in Frei (2014).
* VerticalProfileTheilSen. Uses Theil-Sen linear regression (as per Wilks (2019)) to estimate the background, which is more resistant to data outliers than the VerticalProfile method.
* MeanOuterCircle. Sets a constant background based on the mean value of observations within the outer circle.
* MedianOuterCircle. Uses the median value of observations within the outer circle as a constant background.
* External. Allows users to provide their own background values.

The output includes a quality flag _p_-vector for each observation and diagnostics for any observations flagged as unreliable, such as the z-score, in line with the core SCT algorithm described subsequently.

| flag | description |
|------|-------------|
| -999 | missing flag (observation not checked) |
| 0  | good observation |
| 1  | bad observation |
| 11 | isolated observation, it is the only observation inside the inner circle |
| 12 | isolated observation, less than `num_min_outer` observations inside outer circle |

The`sct_resistant` function necessitates defining two distinct ranges around each observed value: the _valid_ value range (`values_minv`, `values_maxv`) and the _admissible_ value range (`values_mina`, `values_maxa`). Users must determine the minimum (_valid_ range) and maximum (_admissible_ range) levels of uncertainty for an independent estimate of a given observation. Consequently, if the discrepancies between observations and independent estimates fall within the valid value range in a predefined area, the observations are deemed reliable. Conversely, significant deviations beyond the admissible value range from the independent estimate cast doubt on the observed value. This concept is depicted in the figures [Figure](images/sct_crosssec.jpg) for the cross-section and [Figure](images/sct_scheme.jpg) for the scheme.

To illustrate, consider setting ranges for temperature. A valid value range might be ±1°C around observed values, indicating that an independent estimate within this margin is acceptable. In contrast, an admissible value range of ±20°C implies that any independent estimate beyond this threshold potentially signifies an unreliable observation.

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
