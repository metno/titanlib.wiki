Validates observations based on spatial properties and first-guess values.

Spatial consistency test (SCT) of a set of observations with a first guess for the observed values.


# Function Signature

```R
//-----------------------------------------------------------------------------
// start SCT with first guess //
ivec titanlib::sct_with_fg(const Points& points,
        const vec& values,
        const vec& background_values,
        float values_min,
        float values_max,
        int num_min,
        int num_max,
        float inner_radius,
        float outer_radius,
        int num_iterations,
        float min_horizontal_scale,
        float max_horizontal_scale,
        float vertical_scale,
        const vec& pos,
        const vec& neg,
        const vec& eps2,
        const vec& min_obs_var,
        bool diagnostics,
        const std::string& filename_diagnostics,
        vec& sct_scores,
        const ivec& obs_to_check)
```

Description:
* points: Longitude, latitude, and elevation of observation locations
* values: Observed values
* background_values: First-guess values at observation locations
* values_min: Minimum acceptable observed value (set equal to values_max to ignore)
* values_max: Maximum acceptable observed value (set equal to values_min to ignore)
* num_min: Minimum required observations within the outer radius (must be > 1)
* num_max: Maximum observations used for the test (must be > num_min)
* inner_radius: Radius for flagging [m]
* outer_radius: Radius for computing OI [m]
* num_iterations:    Maximum iterations (stops if no new flags are set)
* min_horizontal_scale: Minimum horizontal decorrelation length [m]
* max_horizontal_scale: Maximum horizontal decorrelation length [m]
* vertical_scale: Vertical decorrelation length [m]
* pos: Allowed positive deviation
* neg: Allowed negative deviation
* eps2: Observation-to-background error variance ratio (e.g., 0.5 means observations are trusted twice as much as the background)
* min_obs_var: Minimum observation error variance (reflects estimated representativeness error or expected observation uncertainty at min_horizontal_scale)
* diagnostics: Should we write the diagnostics on a file? True or False
* filename_diagnostics: Diagnostics filename
* obs_to_check: Observations to be checked (1 = check, 0 = ignore)

Returns:
* Flags indicating suspect observations (1 = suspect, 0 = good)
* sct_scores SCT (Gross error) score per observation (higher values indicate a greater likelihood of measurement or large representativeness error)

