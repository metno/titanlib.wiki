Functions have different signatures, but in general have the following inputs:

- station data: **latitude**, **longitude**, **elevation**
- observations: **values**
- parameters for test: e.g. **radius**, **threshold**
- outputs: **flags**

As an example, consider the buddy check:

```
status = buddy_check(lats, lons, elevs, values, radius, flags)
```