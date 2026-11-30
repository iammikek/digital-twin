<!-- Source: PHP Documentation, php/doc-en, reference/yaf/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Installation

<https://pecl.php.net/package/yaf>.

Yaf has no external dependencies. Install it with:

    $ pecl install yaf

       

As of 3.3.8, Yaf can also be installed with [PIE](https://github.com/php/pie), the PHP Installer for Extensions:

    $ pie install laruence/yaf

       

The source code is hosted on [GitHub](https://github.com/laruence/yaf). To build the extension from source:

    $ git clone https://github.com/laruence/yaf.git
    $ cd yaf
    $ phpize
    $ ./configure --enable-yaf
    $ make && make install

       

and load it by adding the following line to the `php.ini`:

    extension=yaf.so
