
The C++ library and python bindings can be installed separately like this:

```
sudo make install
sudo make install-python
```

To build the library and packages (and not install them), run:

```
make titanlib
make build-python
make build-r
```

*Unit tests* are written in the tests/ directory. The tests rely on the python interface to titanlib being installed (see above). Use nosetests3 to run all tests. First install the python library  and the nose package (pip3 install nose) then run the following:

```bash
nosetests3
```

To *build the documentation*, run the following from the build directory:

```bash
make doc_doxygen
```

The html documentation will appear in build/doxygen/html.

To build a *debug version* of the library, use the following options when running cmake:

```bash
cmake .. -DCMAKE_BUILD_TYPE=DEBUG
```