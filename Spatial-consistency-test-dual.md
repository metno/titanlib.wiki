`sct_dual` is a Spatial Consistency Test (SCT) for dichotomous (yes/no) variables.

The vector with the _p_ observed values is `values` and their position vectors are given as `points` (latitude, longitude and elevation).
The user can specify which observations to check through the _p_-vector `obs_to_check` (_i_ th element: 1, check the _i_ th observation; 0, use the  _i_ th observation without checking it).

Analogously to `sct` and `sct_resistant`, `sct_dual` is applied in a moving window fashion across the domain.
The algorithm identifies several _centroid_ observations and around each of them an inner circle and an outer circle are defined.
The procedure allows us to adapt the test locally and to optimize computational resources and calculation times.

The observations are divided into the two classes: "yes, an event happened", or "no, an event did not happen".
In each outer circle, there are two sub-networks of observations. 
The yes-network (w1) and the no-network (w0). We assume that information is distributed in space through correlation functions, analougously to what happen for statistical interpolation with error correlation matrices.
At each observation location, the leave-one-out integral data influence (idiv) is obtained for each of the two sub-networks. The two values w1\_idiv and w0\_idiv are then obtained.
The larger of those two values corresponds to the best guess between "yes" and "no" derived by the neighbours, which is also a guess that is independent from the actual observation.
If there is a mismatch between the actual obtained w value and the best guess, then we have a canditate bad observation.
Note that when computing a best guess we assume all buddies are good ones. Then, a bad buddy may cause a good observation to be misjudged as bad. For this reason we allow for the rejection of just one bad observation at a time. We reject the one where the mismatch between actual value and best guess is the worst.

To quantify the mismatches, we use the relative information content of w1\_idiv with respect to w0\_idiv (and viceversa I(0wrt1)):

  I(1wrt0) = w1\_idiv * log( w1\_idiv / w0\_idiv)

(see e.g. page 12 of Tarantola's Book "Inverse problem theory" (2005).)
which is equivalent to defining the distance between w1_idiv and w0_idiv not through difference but in a more complicated way.
If no mismatches are found, then all observations are good ones.
 
In areas of transition between "yes" and "no" regions, a good observation can be mistaken for a bad one. For this reason, the user is allowed to set a test\_threshold for the relative information content and an observation is flagged as bad only if the relative information content I is larger than the threshold.

Note that if both w1\_idiv and w0\_idiv are small numbers (close to zero), then we are dealing with an observation that is rather distant from its buddies.
The distance is specified with respect to the metric defined by the correlation functions.
In this case, we consider the observation good.

Returned values are: the _p_-vector of the quality flags and diagnostics for the bad observations (the z-score, see the SCT-core algorithm reported in the following).

| flag | description |
|------|-------------|
| -999 | missing flag (observation not checked) |
| 0  | good observation |
| 1  | bad observation |
| 11 | isolated observation, it is the only observation inside the inner circle |
| 12 | isolated observation, less than `num_min_outer` observations inside outer circle |

The situation is illustrated in the [Figure](images/test_dual_sct.png) [Figure](images/sct_dual_If1wrtf2.png).

 ![Image](images/test_dual_sct.png)
 ![Image](images/sct_dual_If1wrtf2.png)

## Example (R-code)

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
