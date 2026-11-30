<!-- Source: PHP Documentation, php/doc-en, reference/phar/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

You may optionally wish to enable the [zlib](#book.zlib) and [bzip2](#book.bzip2) extensions to take advantage of compressed phar support. In addition, to take advantage of OpenSSL signing, the [OpenSSL](#book.openssl) extension must be enabled.

If [zend.multibyte](#ini.zend.multibyte) is enabled, [zend.detect_unicode](#ini.zend.detect-unicode) must be enabled as well.

## Resource Types

The Phar extension provides the `phar` stream, which allows accessing files contained within a phar transparently. See also the [description of the Phar file format](#phar.fileformat).
