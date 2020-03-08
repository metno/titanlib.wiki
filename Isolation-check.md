Stations that are isolated in space (i.e. no nearby stations) are difficult to QC with spatial methods. In many cases, these should be removed since we have no independent information to verify their accuracy.

The isolation check flags stations that have too few buddies within a specified radius.

## Parameters

The `radius` argument specifies the search radius in meters. `nnim` specifies the minimum required number of stations within the radius.