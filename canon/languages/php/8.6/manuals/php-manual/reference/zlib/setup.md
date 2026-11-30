<!-- Source: PHP Documentation, php/doc-en, reference/zlib/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

This module uses the functions of [zlib](https://www.zlib.net/) by Jean-loup Gailly and Mark Adler. As of PHP 8.4.0, the minimum zlib version required is 1.2.11. Prior to PHP 8.4.0, the minimum zlib version required was 1.2.0.4.

## Resource Types

This extension defines a file pointer resource returned by `gzopen`. Prior to PHP 8.0.0, `zlib.deflate` and `zlib.inflate` resources were also defined.
