<!-- Source: PHP Documentation, php/doc-en, reference/svm/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

Libsvm itself is required, and is available through some package management - libsvm-devel for RPM based system or libsvm-dev for Debian based ones. Alternatively it is available direct from the website. If installing from the [official website](https://www.csie.ntu.edu.tw/~cjlin/libsvm) then some steps will need to be taken as the package does not install automatically. For example, assuming the latest version is 3.1:

    wget http://www.csie.ntu.edu.tw/~cjlin/cgi-bin/libsvm.cgi?+http://www.csie.ntu.edu.tw/~cjlin/libsvm+tar.gz
    tar xvzf libsvm-3.1.tar.gz
    cd libsvm-3.1
    make lib
    cp libsvm.so.1 /usr/lib
    ln -s libsvm.so.1 libsvm.so
    ldconfig
    ldconfig --print | grep libsvm

      

This last step should show libsvm is installed.

## Installation

<https://pecl.php.net/package/svm>
