SCT resistant is an alternative SCT which is more resistant to outliers in the observations.

For SCT resistant, we have decided to specify two ranges of values around each observed values.
The two ranges are the range of _valid_ values and the range of _admissible_ values.
They quantify uncertainties specifically for the application the user wants to use the SCT for.
The situation is illustrated in the [Figure](images/sct_crosssec.jpg) for the cross-section drawn in [Figure](images/sct_scheme.jpg).
An Example may clarify how to set those ranges. 
For temperature, the range of valid values could be plus/minus 1 degC from the observed values, because for each observation we accept that an independent estimate based on neighboring observations within this range is good _enough_. The range of admissible values could be set to plus/minus 20 degC, because an independent estimate outside this range would make us question the observed value.

The main algorithm is (see the Figures as references):

* The following loop is repeated several times, up to `num_iterations`, each time learning from the previous iteration and testing only those observations that are left without a decision. 
  As a measure of precaution, during the first iteration, SCT-core is used only to identify bad observations.
  The iteration of the loop should end when no bad observations are flagged.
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
* compute the normalized deviations _z_ = ( _chi_ - median( _chi_ ) ) / interquartile_range( _chi_ ) for the observations to test
* if at least one of the p\_test observations to test has a _z_ value that is outside the specified thresholds (`tpos` and `tneg`) THEN
    * flag the observation with the worst _z_ as bad
* ELSE
    * flag all observations as good ones

Background inside the outer circle. Available options are:

* VerticalProfile. Estimate the background as a function of the observation elevations as done in the paper by Frei (2014). Optimized for temperature profiles in complex terrains.
* VerticalProfileTheilSen. Estimate the background as a function of the observation elevations with the Theil-Sen linear regression (Wilks (2019)). If compared to VerticalProfile, this option implements a method that is more resistant to outliers in the data.
* MeanOuterCircle. The background is constant and it is set to the mean value of the observations.
* MedianOuterCircle. The background is constant and it is set to the median value of the observations.
* External. The background values are given by the user.

 ![Image](images/sct_scheme.jpg)
 ![Image](images/sct_crosssec.jpg)

## Example

```R
lats <- c(60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60)
lons <- 10 + 0.005 * 0:(length(lats)-1)
elevs <- rep(0, length(lats))
values <- round( 10*sin(lons*2*base::pi/(max(lons)-min(lons))), 2)
obs_to_check = rep(1, length(lats))
background_values = rep(0, length(lats))
background_elab_type = "MedianOuterCircle"
N = length(lats)
num_min_outer = 3
num_max_outer = 10
inner_radius = 20000
outer_radius = 50000
num_iterations = 10
num_min_prof = 1
min_elev_diff = 100
min_horizontal_scale = 250 
max_horizontal_scale = 100000
kth_closest_obs_horizontal_scale = 2
vertical_scale = 200
tpos = rep(1,N) * 16
tneg = rep(1,N) * 16
eps2 = rep(1,N) * 0.5
values_mina = values - 20
values_maxa = values + 20
values_minv = values - 1
values_maxv = values + 1
debug = T
points = Points(lats, lons, elevs)
res <- sct_resistant(points, values, obs_to_check, background_values, background_elab_type, num_min_outer, num_max_outer, inner_radius, outer_radius, num_iterations, num_min_prof, min_elev_diff, min_horizontal_scale, max_horizontal_scale, kth_closest_obs_horizontal_scale, vertical_scale, values_mina, values_maxa, values_minv, values_maxv, eps2, tpos, tneg, debug)
```
