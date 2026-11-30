<!-- Source: PHP Documentation, php/doc-en, reference/fdf/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

You need the FDF toolkit SDK available from <https://www.adobe.com/devnet/acrobat/fdftoolkit.html>. As of PHP 4.3.0 you need at least SDK version 5.0. The FDF toolkit library is available in binary form only, platforms supported by Adobe are Win32, Linux, Solaris and AIX.

## Resource Types

Most fdf functions require a `fdf` resource as their first parameter. A `fdf` resource is a handle to an opened fdf file. `fdf` resources may be obtained using `fdf_create`, `fdf_open` and `fdf_open_string`.
