<!-- Source: PHP Documentation, php/doc-en, reference/sodium/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

This extension requires [libsodium](https://libsodium.org/) ≥ 1.0.8.

## Installation

As of PHP 7.2.0 this extension is bundled with PHP. For older PHP versions this extension is available via PECL.

### Linux Systems

In order to use this extension you must compile PHP with sodium support by using the `--with-sodium[=DIR]` configure option.

### Windows

In order to use this extension you have to add `extension=php_sodium.dll` to `php.ini`.

### Installation via PECL

<https://pecl.php.net/package/libsodium>
