<!-- Source: PHP Documentation, php/doc-en, reference/taint/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

<https://pecl.php.net/package/taint>.

Install it with PECL:

    $ pecl install taint

      

The source code is hosted on [GitHub](https://github.com/laruence/taint). To build the extension from source:

    $ git clone https://github.com/laruence/taint.git
    $ cd taint
    $ phpize
    $ ./configure
    $ make
    $ sudo make install

      

Then enable the extension by adding `extension=taint.so` (or `extension=php_taint.dll` on Windows) to `php.ini`, and set [taint.enable](#ini.taint.enable) to `1`.

> [!WARNING]
> Taint is a development and auditing tool. Do not enable it in production environments: the instrumentation slows every request down and disables the OPcache JIT, and the warnings may leak request data into logs.
