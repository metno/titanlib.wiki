`fgt` implements a simplified spatial consistency test (SCT), which does not require optimal interpolation (OI) or matrix inversions, therefore it runs faster than OI-based SCTs.
The FGT algorithms are similar to those of `sct_resistant`, except that `fgt` compares observations and background values, without refining the background estimate trough the further OI step of spatial analysis.
Ideally, it could be used as a pre-processing step of `sct` or `sct_resistant` to remove those observations that are more likely to be bad and speed up the quality control chain.

Input / Output is similar to `sct_resistant`, therefore we redirect to the corresponding wiki page ( [[Spatial-consistency-test-resistant]] ).
There is a remarkable difference though, `fgt` allows for the specification of the _p_-vector `background_uncertainties`, which is an optional argument that can be used when the `background_elab_type` is set to "External".
`background_uncertainties` quantifies the uncertainty of each of the background values given as input (default value is 1, such that if not specified it does not have any influence in the determination of _chi_ in the FGT-core algorithm).
As an example, suppose that the background is extracted from a numerical weather prediction ensemble of fields, then `background_values` could be the ensemble means and `background_uncertainties` could be set to the standard deviations.

The main algorithm is the same as for `sct_resistant`, except for the "core" part, where the SCT-core is replaced by FGT-core.
FGT-core algorithm is:

* collect the statistics of the variable _chi_ = abs( observation - background) / `background_uncertainty` considering only those values when background is within the range of admissible values.
* if the user chooses a basic version of the test (i.e. `basic` is set to true) THEN
    * _z_ = _chi_
* ELSE
    * compute the normalized deviations _z_ = ( _chi_ - median( _chi_ ) ) / interquartile_range( _chi_ ) for the observations to test
* if at least one of the p\_test observations to test has a _z_ value that is outside the specified thresholds (`tpos` and `tneg`) THEN
    * flag the observation with the worst _z_ as bad
* ELSE
    * flag all observations as good ones

## Example (R-code)

```R
lats = c(60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60)
lons = 10 + 0.005 * 0:(length(lats)-1)
elevs = rep(0, length(lats))
values = round( 10*sin(lons*2*base::pi/(max(lons)-min(lons))), 2)
obs_to_check = rep(1, length(lats))
background_values = rep(0, length(lats))
background_uncertainties = rep(1, length(lats))
background_elab_type = "MedianOuterCircle"
N = length(lats)
num_min_outer = 3
num_max_outer = 10
inner_radius = 20000
outer_radius = 50000
num_iterations = 10
num_min_prof = 0
min_elev_diff = 100
min_horizontal_scale = 250 
max_horizontal_scale = 100000
kth_closest_obs_horizontal_scale = 2
tpos = rep(1,N) * 5
tneg = rep(1,N) * 5
values_mina = values - 20
values_maxa = values + 20
values_minv = values - 1
values_maxv = values + 1
debug = T
points = Points(lats, lons, elevs)
res<-fgt( points, values, obs_to_check, background_values, background_uncertainties, background_elab_type, num_min_outer, num_max_outer, inner_radius, outer_radius, num_iterations, num_min_prof, min_elev_diff, values_mina, values_maxa, values_minv, values_maxv, tpos, tneg, debug)
```
