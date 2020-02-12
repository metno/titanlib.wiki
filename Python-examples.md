# Using the functional API
```python
import titanlib
status, flags = titanlib.range_check([-4,2],[1],[3])
```

# Using the object-oriented API
```python
import titanlib
dataset = titanlib.Dataset([60,60], [10, 11], [0, 100], [-4, 2])
dataset.range_check([1], [3])
print([i for i in dataset.flags[:]])
