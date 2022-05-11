The metadata check flags stations with invalid latitude, longitude, and/or elevations.

## Input parameters

| Parameter   | Type | Unit | Description |
| ----------- | ---- | ---- | ----------- |
| points | Points | | Point object with station position |
| check_lat* | bool |  | Should latitudes be checked? |
| check_lon* | bool |  | Should longitudes be checked? |
| check_elev* | bool |  | Should elevations be checked? |
| check_laf* | bool |  | Should land area fractions be checked? |

\* optional. All optional parameters default to `true`.

## Returned parameters

| Parameter   | Type | Unit | Description |
| ----------- | ---- | ---- | ----------- |
| flags | ivec |  | Quality control flag (0=OK, 1=bad) |

## Python examples

```python
flags = titanlib.metadata_check(
    points, True, True, True, True
)
```