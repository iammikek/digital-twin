<!-- Source: PHP Documentation, php/doc-en, reference/openssl/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

In order to use the OpenSSL functions you need to install the [OpenSSL](https://www.openssl.org/) library. PHP 7.0 requires OpenSSL \>= 0.9.8, \< 1.2. PHP 7.1-8.0 requires OpenSSL \>= 1.0.1, \< 3.0. PHP \>= 8.1 requires OpenSSL \>= 1.0.2, \< 4.0. PHP \>= 8.4 requires OpenSSL \>= 1.1.1, \< 4.0.

> [!WARNING]
> You are strongly encouraged to use a maintained OpenSSL version, otherwise your web server could be vulnerable to attack.

## Resource Types

Prior to PHP 8.0.0, there were 3 resource types defined in the OpenSSL module: `OpenSSL key`, `OpenSSL X.509`, `OpenSSL X.509 CSR`
