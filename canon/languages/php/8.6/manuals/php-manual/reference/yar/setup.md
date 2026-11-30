<!-- Source: PHP Documentation, php/doc-en, reference/yar/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

The cURL library is required for the HTTP and HTTPS transports. The TCP transport is implemented with plain sockets and needs no extra library.

The [JSON](#book.json) extension is required, which is bundled with PHP and always available as of PHP 8.0.0.

To use the `msgpack` packager, the [msgpack](https://pecl.php.net/package/msgpack) extension must be installed and Yar must be built with the `--enable-msgpack` configure option.

## Installation

Yar can be installed in one of three ways: via PECL, via PIE, or by building it from source.

<https://pecl.php.net/package/yar>.

<div class="example">

<div class="title">

Installing Yar with PECL

</div>

```
pecl install yar

   
```

</div>

As of Yar 2.4.0, the extension can be installed with [PIE](https://github.com/php/pie), the PHP Installer for Extensions, by running the following on the command line.

<div class="example">

<div class="title">

Installing Yar with PIE

</div>

```
pie install laruence/yar

   
```

</div>

The msgpack packager can be enabled at install time:

<div class="example">

<div class="title">

Installing Yar with PIE and msgpack

</div>

```
pie install laruence/yar --enable-msgpack

   
```

</div>

The source code is hosted on [GitHub](https://github.com/laruence/yar). To build the extension from source, run the following on the command line, replacing the paths with those of the local PHP installation.

<div class="example">

<div class="title">

Building Yar from source

</div>

```
/path/to/phpize
./configure --with-php-config=/path/to/php-config
make && make install

   
```

</div>

The following `configure` options are available:

`--with-curl`  
Location of the cURL installation, if it is not found in the default include paths.

`--enable-msgpack`  
Enables the `msgpack` packager and makes the `msgpack` extension an optional dependency. When Yar is built with this option, the default value of [yar.packager](#ini.yar.packager) becomes `msgpack`.

`--enable-epoll`  
Uses Linux `epoll` instead of `select()` for I/O multiplexing, available as of Yar 2.1.2. This can improve `Yar_Concurrent_Client` performance under high concurrency. It only takes effect on Linux; on other platforms it is silently ignored.

## Resource Types

This extension does not define any resources.
