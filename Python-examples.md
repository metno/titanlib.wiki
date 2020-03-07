The function signature for python is similar to the C++ signatures, except that variables passed by reference in C++ are instead return variables.

## Using the functional API
```python
import titanlib
status, flags = titanlib.range_check([-4,2],[1],[3])
```

## Using the object-oriented API

The Dataset class stores the lats, lons, elevs, and values internally. It also stores the flags, which can be retrieved after a test has been run.

Run the range_check on all values:

```python
import titanlib
dataset = titanlib.Dataset([60,60,61], [10, 11, 12], [0, 100, 0], [-4, 2, 1])
dataset.range_check([1], [3])
print([i for i in dataset.flags[:]])
```

Run the range_check on a subset of values:

```python
import titanlib
dataset = titanlib.Dataset([60,60,61], [10, 11, 12], [0, 100, 0], [-4, 2, 1])
dataset.range_check([1], [3], [1, 2])
print([i for i in dataset.flags[:]])
```