## Installing the python bindings on Linux

The easiest is to install the latest release of the package using pip, which comes with precompiled binaries so no non-python dependencies are required:

For python version <=3.11 (release version of titanlib)
```bash
pip install titanlib
pip install numpy==1.26.3
```

For python version 3.12, 3.11 or 3.10 (pre-release version of titanlib)
```bash
pip install titanlib==0.3.4.dev3
pip install numpy==1.26.3
```


To check that the installation worked, run the following in python:
```python
import titanlib
print(titanlib.version())
```
## Full titanlib installation from source

### Installation

### 1) Download source code

Either download the source code from the [latest release](https://github.com/metno/titanlib/releases) or the [newest development version](https://github.com/metno/titanlib/releases/tag/v0.3.4.dev3), unzip
the file and navigate into the extracted folder; or clone the repo from github.

### 1) Install dependencies
- [Boost](https://www.boost.org/) >= 1.59
- [GNU Scientific Library](https://www.gnu.org/software/gsl/)

#### On Ubuntu Bionic
 These can be installed like this:
```bash
sudo apt-get update
sudo apt-get install libboost-all-dev
sudo apt-get install libgsl-dev libblas-dev
sudo apt install swig cmake
sudo apt-get install doxygen

```

#### In a conda environment

The dependencies can alternatively be installed in a conda environment. To do so, use the deps.yml file contained in titanlib and type:

```bash
conda env create --file=deps.yml
```

This will create a conda environment named condatitanlib. Then activate this conda environment using:

```bash
conda activate condatitanlib
```

The command to quit this environment is:
```bash
conda deactivate
```


### 3) Set up cmake installation

```bash
mkdir build
cd build
cmake ..
```

#### Example of useful options for cmake :

##### Install the library in a different directory

If you don't have sudo rights or want to install the library in a different directory, you can add the following argument to the cmake command :

```bash
-DCMAKE_INSTALL_PREFIX=your_directory_here
```

Replace _your_directory_here_ with the desired installation path.


##### Installation without R-binding:

Use the cmake command with:
```bash
-DBUILD_R=OFF
```


##### Installation using debug/release compilation options:


Debug or release compilations options are available. The option changes the compilations flags.
Use the cmake command with:

```bash
-DCMAKE_BUILD_TYPE=RELEASE -B ./release
```

or

```bash
-DCMAKE_BUILD_TYPE=BEBUG -B ./debug

```

-B creates the build repertory (if using this command mkdir command is not needed):

Then continue the installation from the chosen build repertory.
For instance with ./release as build repertory:

```bash
cd ./release
```


### 4) Install the C++ library

```bash
sudo make install
```
This will install the library in `/usr/local/lib/libtitanlib.so` or in your chosen repertory if -DCMAKE_INSTALL_PREFIX was used as cmake option.



### 5) Install the python bindings

Installation is tested for instance with Python 3.10.4.

```bash
make install-python-user -j 8
```

This installs the python bindings in
`~/local/lib/python3.6/site-packages/titanlib.py`. To install the python bindings system-wide, use `sudo make install-python` instead.

It is possible to compile in parallel using the option -j N, where N is the number of workers (see https://docs.python.org/3/library/compileall.html).

### 6) Install the R bindings

```bash
make build-r
```

Currently, the R package is not installed centrally, but instead is placed in `build/swig/R/titanlib.R` where you also have `titanlib.so`.