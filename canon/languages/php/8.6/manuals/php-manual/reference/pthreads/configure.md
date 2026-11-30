<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

Use `--enable-maintainer-zts` when compiling PHP.

Windows users should include `php_pthreads.dll` into `php.ini`

> [!NOTE]
> Windows users also have to make sure that `pthreadVC2.dll` (included with the distribution) is present in one of the folders specified in the `PATH` environment variable.
