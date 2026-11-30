<!-- Source: PHP Documentation, php/doc-en, reference/wkhtmltox/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

libwkhtmltox source and binary releases are distributed at [wkhtmltopdf.org](https://wkhtmltopdf.org).

> [!CAUTION]
> Windows users need to take the additional step of adding `wkhtmltox.dll` to their `PATH`.

## Installation

The source code of this extension, and binaries for Windows are hosted by [github](https://github.com/krakjoe/wkhtmltox),

Fetching the source code and building the extension:

       
    git clone https://github.com/krakjoe/wkhtmltox
    cd wkhtmltox
    phpize
    ./configure --with-wkhtmltox=/path/to/wkhtmltox/installation
    make
    sudo make install
       
       

Fetching updates and rebuilding the extension:

       
    cd wkhtmltox
    phpize --clean
    git pull origin master
    phpize
    ./configure --with-wkhtmltox=/path/to/wkhtmltox/installation
    make
    sudo make install
