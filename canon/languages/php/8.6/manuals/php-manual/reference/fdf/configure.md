<!-- Source: PHP Documentation, php/doc-en, reference/fdf/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

<https://svn.php.net/viewvc/pecl/fdf>.

This extension is no longer bundled with PHP.

> [!NOTE]
> If you run into problems configuring PHP with fdftk support, check whether the header file `fdftk.h` and the library `libfdftk.so` are at the right place. The `configure` script supports both the directory structure of the FDF SDK distribution and the usual `DIR/include` / `DIR/lib` layout, so you can point it either directly to the unpacked distribution directory or put the header file and the appropriate library for your platform into e.g. `/usr/local/include` and `/usr/local/lib` and configure with `--with-fdftk=/usr/local`.

> [!NOTE]
> `fdftk.dll`
