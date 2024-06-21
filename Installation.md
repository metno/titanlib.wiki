## Installing the python bindings on Linux

The easiest is to install the latest release of the package using pip, which comes with precompiled binaries so no non-python dependencies are required:

```bash
pip install titanlib
```

To check that the installation worked, run the following in python:
```python
import titanlib
print(titanlib.version())
```
## Full titanlib installation from source

### 1) Install dependencies
- [Boost](https://www.boost.org/) >= 1.59
- [GNU Scientific Library](https://www.gnu.org/software/gsl/)

On Ubuntu Bionic, these can be installed like this:
```bash
sudo apt-get update
sudo apt-get install libboost-all-dev
sudo apt-get install libgsl-dev libblas-dev
sudo apt install swig cmake
sudo apt-get install doxygen

```

### 2) Download source code

Either download the source code from the [latest release](https://github.com/metno/titanlib/releases), unzip
the file and navigate into the extracted folder; or clone the repo from github.


### 3) Set up cmake installation

```bash
mkdir build
cd build
cmake ..
```

### 4) Install the C++ library

```bash
sudo make install
```
This will install the library in `/usr/local/lib/libtitanlib.so`.
If you don't have sudo rights or want to install the library in a different directory, you can use the following cmake command:

```bash
cmake .. -DCMAKE_INSTALL_PREFIX=your_directory_here
```

Replace _your_directory_here_ with the desired installation path.



Alternatively steps 3 and 4 can be done at the same time using option -B creates the build, and additional options can be given. The build type can be chosen using -DCMAKE_BUILD_TYPE: RELEASE and DEBUG are the possible build types. -DBUILD_R=OFF can be used if one don't use titanlib in R.
 
```bash
cmake -DBUILD_R=OFF -DCMAKE_BUILD_TYPE=DEBUG -B ./build
```




### 5) Install the python bindings

```bash
make install-python-user
```

This installs the python bindings in
`~/local/lib/python3.6/site-packages/titanlib.py`. To install the python bindings system-wide, use `sudo make install-python` instead.

### 6) Install the R bindings

```bash
make build-r
```

Currently, the R package is not installed centrally, but instead is placed in `build/swig/R/titanlib.R` where you also have `titanlib.so`.