<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

pthreads requires a build of PHP with ZTS (Zend Thread Safety) enabled (`--enable-zts`, or on non-Windows systems prior to PHP 8.0.0, `--enable-maintainer-zts`)

> [!CAUTION]
> Zend Thread Safety cannot be enabled post build; it is a build time configuration option.

pthreads should build anywhere there is a working Posix Threads header (pthread.h) and ZTS build of PHP, including Windows (using the pthread-w32 project from redhat).

## Installation

pthreads releases are hosted by PECL and the source code by [github](https://github.com/krakjoe/pthreads), the easiest route to installation is the normal PECL route: <https://pecl.php.net/package/pthreads>.

Windows users can download prebuilt release binaries from the [PECL](https://pecl.php.net/package/pthreads) website.

> [!CAUTION]
> Windows users need to take the additional step of adding pthreadVC2.dll (distributed with Windows releases) to their `PATH`.
