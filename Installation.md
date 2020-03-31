
Here are installation instructions for Ubuntu Bionic. First, install the pre-requisites:

```
sudo apt install swig doxygen r-base-core libboost-dev libproj-dev cmake libgsl-dev python3-setuptools python3-nose python3-numpy python3-scipy
```

Next, configure the installation cmake. Create a build directory and perform the
installation there:

```
mkdir build
cd build
cmake ../
```

To compile the library and bindings, run

```bash
make all
sudo make install
```

To install the bindings, run
```bash
make install-python-user
make build-r
```

This will install the library in `/usr/local/lib/libtitanlib.so`, the python bindings in
`~/local/lib/python3.6/site-packages/titanlib.py`. To install the python bindings
system-wide, use `sudo make install-python`.  Currently, the R package is not installed
centrally, but instead is placed in `SWIG/R/titanlib.R`.