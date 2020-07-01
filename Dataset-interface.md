Titanlib also includes a dataset class that simplifies the running of multiple tests on the same data.

First a dataset object is created. All titanlib functions can be run on this dataset. The functions are similar to the regular API except that the station metadata and observations need not be specified, since they are stored in the dataset object.

The dataset object also keeps track of which observations have been flagged by earlier tests and only uses non-flagged observations in subsequent tests.

The final flags can be retrieved from the dataset object at the end.

Here is an example:
```
dataset = titanlib.Dataset(lats, lons, elevs, values)
dataset.range_check(min, max)
print(dataset.flags)
```

