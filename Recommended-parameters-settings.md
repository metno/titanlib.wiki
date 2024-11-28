It is difficult to give a blanket recommendation of default values for the test parameters, because they depend so strongly on the specifics of the data being tested. The type of data being tested, density of the network, prevalence of systematic errors, climatology of the local area, etc. will all greatly affect the ideal arguments. Still, we will do our best to provide some recommendations:

## Examples of parameters

In [titanlib-settings discussion](https://github.com/metno/titanlib/discussions/categories/titanlib-settings) users can share the settings they are using. Settings used operationally at MET Norway for [seNorge](https://github.com/metno/titanlib/discussions/36) and [MET Nordic analysis](https://github.com/metno/titanlib/discussions/35) are available for both temperature and precipitation. 


## Manual tuning of parameters

[Titantuner](https://github.com/metno/titantuner) presents a GUI for manually tuning parameters. Users can manipulate the parameters directly, and see how their changes affect which data points are flagged. The parameters can be manually adjusted until the sets of flagged and unflagged data are sensible. Illustrations showing how the tests can be combined and tuned are given in [titantuner wiki example section] (https://github.com/metno/titantuner/wiki/examples_temperature).

## Automatic tuning of parameters (Work in progress)

If you don't have the required expertise to determine the ideal values yourself, the next best thing is to automatically tune them using [titantuner autotune](https://github.com/metno/titantuner/blob/master/titantuner/autotune.py). 

Titantuner's autotune functionality can introduce a perturbations into a reference dataset, then perform a gradient descent using the parameters to minimise a cost function. This eventually spits out the set of parameters that produced the best ratio of correctly flagged perturbations to false alarms.

To get good result with automatic tuning, you should feed it a dataset that is representative of the data you would like to QC, but with as few errors as possible (perhaps manually QCed?). It is important to minimise the number of errors in the data, as undetected errors would otherwise be seen as false alarms under well adjusted parameters, skewing the cost function.
