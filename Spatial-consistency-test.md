The SCT compares each observations to what is expected given the other observations in the nearby area. If the deviation is large, the observation is removed.

## Parameters

When a given observation is being processed, the `outer_radius` [m] defines which other observations will be used to determine if the observation should be flagged or not. This can be computationally expensive, if a new circle of observation is used when processing the next observation. To save time, the calculations used for one observation can be reused for all other observations within the `inner_radius` [m]. 

The test will only be performed if there are at least `num_min` observations inside the outer circle. Also,m to reduce computation time, only the nearest `num_max` observations will be used in the outer circle, even if there are more available observations. The SCT inverts a matrix with the same dimensions as the number of available observations, therefore preventing really large matricies in observation dense areas significantly lowers computation times.

 ![Image](images/sct.png)
