<!-- Source: PHP Documentation, php/doc-en, reference/yac/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

No external library is required.

## Installation

Yac can be installed in one of three ways: via PECL, via PIE, or by building it from source.

<https://pecl.php.net/package/yac>.

<div class="example">

<div class="title">

Installing Yac with PECL

</div>

```
pecl install yac

   
```

</div>

As of Yac 2.3.2, the extension can be installed with [PIE](https://github.com/php/pie), the PHP Installer for Extensions, by running the following on the command line.

<div class="example">

<div class="title">

Installing Yac with PIE

</div>

```
pie install laruence/yac

   
```

</div>

Optional serializers can be enabled at install time:

<div class="example">

<div class="title">

Installing Yac with PIE and a serializer

</div>

```
pie install laruence/yac --enable-json

   
```

</div>

The source code is hosted on [GitHub](https://github.com/laruence/yac). To build the extension from source, run the following on the command line, replacing the paths with those of the local PHP installation.

<div class="example">

<div class="title">

Building Yac from source

</div>

```
/path/to/phpize
./configure --with-php-config=/path/to/php-config
make && make install

   
```

</div>

The following `configure` options are available:

Values are compressed with LZ4 before being stored. The LZ4 compression backend was introduced in Yac 2.4.0, replacing the earlier FastLZ. By default, Yac uses the LZ4 copy bundled with the extension; no extra flag is needed. To link against the system LZ4 library instead, use the `--with-system-lz4` switch, which requires the `lz4.h` header and `liblz4` to be installed.

Alternative serializers can be compiled in with `--enable-json`, `--enable-msgpack` or `--enable-igbinary`, which register the corresponding extension as an optional dependency. The serializer used at runtime is selected with the [yac.serializer](#ini.yac.serializer) ini directive.

## Resource Types

This extension does not define any resources.
