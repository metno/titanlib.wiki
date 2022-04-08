`sct_dual` is based on the definition of an event, which may or may not happen at a location, and the Spatial Consistency Test (SCT) is performed for dichotomous variables (such as, "Yes-event: yes, the event happened" versus "No-event: no, it did not happen").

The vector with the _p_ observed values is `values` and their position vectors are given as `points` (latitude, longitude and elevation).
The user can specify which observations to check through the _p_-vector `obs_to_check` (_i_ th element: 1, check the _i_ th observation; 0, use the  _i_ th observation without checking it).

As for `sct` and `sct_resistant`, `sct_dual` also is applied in a moving window fashion across the domain.
The algorithm identifies several _centroid_ observations and around each of them an inner circle and an outer circle are defined.
The procedure allows us to adapt the test locally and to optimize computational resources and calculation times.

An outer circle must include at least `num_min_outer` observations and only the `num_max_outer` observations closer to the centroid are considered.

Each observation can belong to only one of these two classes: "Yes-event: yes, the event happened", or "No-event: no, the event did not happen".
The event thresholds are observation(e.g. location)-dependent and they are specified through `event_thresholds` and `condition`.
`event_thresholds` can be any number, `condition` needs to be one of: Eq, Gt, Geq, Lt, Leq (equal to, grater than, greater or equal to, ...).

Consider an outer circle around an arbitrary centroid, the event definition splits the observations into two sub-networks, the yes-network and the no-network. We assume that information is distributed in space through correlation functions, as in statistical interpolation with error correlation matrices. The correlation between a pair of points depends on their radial and vertical distances, which are then scaled with respect to two characteristic length scales. The one for the vertical distances is defined by the user `vertical_scale`, while the characteristic length scale in the horizontal is estimated as the average distance between the `kth_closest_obs_horizontal_scale` observations in the outer circle (the user can constrain the range of plausible values with `min_horizontal_scale` and `max_horizontal_scale`).

At each observation location, `sct_dual` first answers the question: given the buddy neighbors, is it more likely that the event will happen here or not? Then, the answer is compared with the actual occurrence of the event at that location and a decision is made.

Consider an arbitrary observation location. The part that needs a guess on the event occurrence based on the buddies is obtained through the calculation of leave-one-out (or leave-that-observation-out) integral data influence (idiv, see Uboldi 2008). The two sub-networks are considered separately, such that two idiv values are obtained at the observation location. The idiv relative to the yes-network is the value idiv(Yes), which quantifies with an index between 0 and 1 the integral influence of the yes-network at that location (0=no influence at all; 1=very much influenced by the yes-network). The idiv relative to the no-network is idiv(No). The concept of integral influence is related to the sensitivity at the observation location with respect to variations that occur anywhere on the network. 
The fact that an observation location is more affected by variations of the yes-network rather than the no-network leads us to think that in that location the event is more likely to happen, and viceversa when the no-network has a larger influence. 

To quantify the distance between the two indices idiv(Yes) and idiv(No), we use the relative information content I(YwrtN) of Yes-event with respect to No-event (and vice-versa I(0wrt1)):

  I(YwrtN) = idiv(Yes) * log( idiv(Yes) / idiv(No))

and the related I(NwrtY):

  I(NwrtY) = idiv(No) * log( idiv(No) / idiv(Yes))

(reference for relative informatio content: see e.g. page 12 of Tarantola's Book "Inverse problem theory" (2005).)

We use I(YwrtN) as the answer to the question: _How much more likely is a Yes-event than a No-event?_ 

I(NwrtY) answers the question: _How much more likely is a No-event than a Yes-event?_

For example, when I(YwrtN) is equal to 0.1, we say that it is 10\% more likely a Yes-event to happen at that location than a No-event.
Negative values of I(YwrtN) happens when idiv(No) is larger than idiv(Yes) and in this case there is no point in asking how much more likely it is a Yes-event compared to a No-event, since we assume a No-event is in fact more likely.
In addition, when I(YwrtN) is large than 1, then the deviation between idiv(Yes) and idiv(No) is big enough to say that we expect the occurrence of a Yes-event. 

The figures [Figure I(YwrtN)](images/z1wrt0.png) and [Figure I(NwrtY)](images/z0wrt1.png) show the two functions I(YwrtN) and I(NwrtY), respectively.
The shaded colors indicate the value of the relative information content given a pair of values (idiv(Yes), idiv(No)), while the dashed lines are isolines for the differences I(YwrtN)-I(NwrtY) and they are shwon only for the part where the relative information content is positive.
Consider [Figure I(YwrtN)](images/z1wrt0.png), the likelihood of occurrence of a Yes-event with respect to a No-event is not simply proportional to the difference idiv(Yes)-idiv(No), instead it depends on the specific idiv(Yes) value. For small idiv(Yes), smaller deviations idiv(Yes)-idiv(No) are more significant than when idiv(Yes) is closer to 1, as it an be seen from the divergence between the dashed lines and the color shaded areas.

The decision on the quality of an observation is made as follows, an observation is flagged as a candidate bad if:

* i) The observations is a Yes-event and ii) the buddies decide that at that location a No-event is at least `test_thresholds`\% more likely to happen than a Yes-event, i.e. I(NwrtY) is larger than a predetermined `test_thresholds`
* i) The observations is a No-event and ii) the buddies decide that at that location a Yes-event is at least `test_thresholds`\% more likely to happen than a No-event, i.e. I(YwrtN) is larger than a predetermined `test_thresholds`

Among all candidate bad observations in an inner circle, only the one with the worst score is flagged as bad. 
If all observations within the inner circle are good ones, then those observations are directly flagged as good ones.
All observations in the outer circle are also flagged as good ones when all of them belong to the same class (i.e. all "Yes", or all "No").

The overall algorithm used to avoid unnecessary rejections is not repeated here, since it is similar to that of `sct_resistant`.

Returned values are: the _p_-vector of the quality flags.

| flag | description |
|------|-------------|
| -999 | missing flag (observation not checked) |
| 0  | good observation |
| 1  | bad observation |
| 11 | isolated observation, it is the only observation inside the inner circle |
| 12 | isolated observation, less than `num_min_outer` observations inside outer circle |

The situation is illustrated in the [Figure](images/test_dual_sct.png).
We assume half of the domain is Yes-event (blue dots) and half No-event (red dots). Then, we place a number of "yes" observations in the "no" region and vice-versa (see the example below for the code).
SCT dual flags the observations of one type that have been placed in the wrong part of the domain (crosses).
There are some exceptions (white squares), which are observations that have not been flagged as bad.
Along the border between the blue and the red regions is where the test is more likely to fail.
The optimization of the `test_thresholds` may improve the performances there.
 
[Figure](images/sct_dual_If1wrtf2.png).

The thick line is the curve of the relative information content of f1 with respect to f2:

  I = f1 * log( f1 / f2)

when f1=0.9. Note that I<0 for f2\>f1.
The thin line is f1-f2.

## Example (R-code)

```R
titanlib_path <- "../build/extras"
dyn.load( file.path( titanlib_path, 
                     paste("SWIG/R/titanlib", .Platform$dynlib.ext, sep="")))
source(   file.path( titanlib_path,"SWIG/R/titanlib.R"))

#---------------------------------------------------------------
# Test with small vectors
lats <- c(60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60)
lons <- 10 + 0.005 * 0:(length(lats)-1)
elevs <- rep(0, length(lats))
#values <- round( 10*sin(lons*2*base::pi/(max(lons)-min(lons))), 2)
values <- rep( 10, length( lats))
values[5] <- 0
values[10] <- 0
#values = c(0, 0, 0, 0, -100)
obs_to_check = rep(1, length(lats))
event_thresholds = 0.1
test_thresholds = 0.8
condition = "Gt"
N = length(lats)
num_min_outer = 3
num_max_outer = 10
inner_radius = 20000
outer_radius = 50000
num_iterations = 10
min_horizontal_scale = 250 
max_horizontal_scale = 100000
kth_closest_obs_horizontal_scale = 2
vertical_scale = 200
debug = T
points = Points(lats, lons, elevs)
res <- sct_dual(points, values, obs_to_check, event_thresholds, condition, num_min_outer, num_max_outer, inner_radius, outer_radius, num_iterations, min_horizontal_scale, max_horizontal_scale, kth_closest_obs_horizontal_scale, vertical_scale, test_thresholds, debug)
print(res)
# check the results of sct woth the following OI
#  first create the data_inner.txt file from sct output with debug=T
#d<-read.table(file="data_inner.txt",header=F,stringsAsFactors=F,strip.white=T)
#lats<-d$V4
#lons<-d$V3
#x<-(lons-10)/0.005*278.329 #278.329*0:(length(lats)-1)
#disth2<-outer(x,x,FUN="-")**2
#dh2<-278.329**2
#S <- exp( -0.5*( disth2 / dh2))
#SRinv <- chol2inv( chol( ( S + diag( x=0.5, length(lats)))))
#yb <- rep( median(d$V5), length(lons))
#yo<-d$V5
#inno <- yo - yb
#SRinv_di <- crossprod( SRinv, inno) 
#ya  <- yb + S %*% SRinv_di
#yav <- yo - 1 / diag( SRinv) * SRinv %*% inno
#plot(d$V3,d$V5)
#lines(d$V3,yb)
#points(d$V3,ya,col="blue")
#points(d$V3,d$V7,col="cyan")
#points(d$V3,yav,col="red")
#points(d$V3,d$V8,col="red")
#points(d$V3,d$V8,col="pink")
#mu <- median(chi)
#sigma <- as.numeric( diff( quantile( chi, probs=c( 0.25, 0.75))))
#sigma_mu <- sigma / length(lats)
#--------------------------------------------------------
# Test with larger vectors
P = 100000
pGE = 0.01 # probability of gross error 0.3 = 30%
lat_mn <- 55
lat_mx <- 70
lon_mn <- 5
lon_mx <- 30
lats = runif( P, min = lat_mn, max = lat_mx)
lons = runif( P, min = lon_mn, max = lon_mx)
elevs = runif( P, min = 0, max = 2500)
# simple vertical profile
values <- rep(10,P)
values[which(lons>=(lon_mn+(lon_mx-lon_mn)/2))] <- 0
#
true_flags <- values; true_flags[] <- 0
values_or <- values
idx <- sample( which( values_or == 10), ceiling(P*pGE/2))
values[idx] <- 0
true_flags[idx] <- 1
idx <- sample( which( values_or == 0), ceiling(P*pGE/2))
values[idx] <- 10
true_flags[idx] <- 1
#
obs_to_check = rep(1,P)
event_thresholds = 0.1
test_thresholds = 0.5
condition = "Gt"
debug = F
num_min_outer = 3
num_max_outer = 50
inner_radius = 30000
outer_radius = 50000
num_iterations = 20
min_horizontal_scale = 500
max_horizontal_scale = 10000
kth_closest_obs_horizontal_scale = 3
vertical_scale = 600
points = Points(lats, lons, elevs)
t0<-Sys.time()
res <- sct_dual(points, values, obs_to_check, event_thresholds, condition, num_min_outer, num_max_outer, inner_radius, outer_radius, num_iterations, min_horizontal_scale, max_horizontal_scale, kth_closest_obs_horizontal_scale, vertical_scale, test_thresholds, debug)
t1<-Sys.time()
print(t1-t0)
flags<-res
a <- length( which( true_flags == 1 & flags == 1))
c <- length( which( true_flags == 1 & flags == 0))
b <- length( which( true_flags == 0 & flags == 1))
d <- length( which( true_flags == 0 & flags == 0))
rand <- (a+c) * (a+b) / (a+b+c+d)
ets <- (a-rand) / (a+b+c-rand)
acc <- (a+d)/(a+b+c+d)
pod <- a/(a+c)
pofa <- b/(b+d)
print( paste("a(bad) b c d", a,"(",length(which( true_flags == 1)),")", b, c, d, a+b+c+d))
print( paste("acc pod pofa ets", round(acc,2), round(pod,2), round(pofa,2), round(ets,2)))
```


 ![Image](images/z1wrt0.png)


 ![Image](images/z0wrt1.png)


 ![Image](images/test_dual_sct.png)



 ![Image](images/sct_dual_If1wrtf2.png)
