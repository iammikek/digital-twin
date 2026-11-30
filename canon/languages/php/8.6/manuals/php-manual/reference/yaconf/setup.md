<!-- Source: PHP Documentation, php/doc-en, reference/yaconf/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

Yaconf requires PHP 7.0 and above.

## Installation

Yaconf can be installed in one of three ways: via PECL, via PIE, or by building it from source.

<https://pecl.php.net/package/yaconf>.

<div class="example">

<div class="title">

Installing Yaconf with PECL

</div>

```
pecl install yaconf

   
```

</div>

Since Yaconf 1.2.0, the extension can be installed with [PIE](https://github.com/php/pie), the PHP Installer for Extensions, by running the following on the command line.

<div class="example">

<div class="title">

Installing Yaconf with PIE

</div>

```
pie install laruence/yaconf

   
```

</div>

The source code is hosted on [GitHub](https://github.com/laruence/yaconf). To build the extension from source, run the following on the command line, replacing the paths with those of the local PHP installation.

<div class="example">

<div class="title">

Building Yaconf from source

</div>

```
/path/to/phpize
./configure --with-php-config=/path/to/php-config
make && make install

   
```

</div>

## Resource Types
