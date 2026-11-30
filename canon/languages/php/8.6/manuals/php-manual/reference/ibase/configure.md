<!-- Source: PHP Documentation, php/doc-en, reference/ibase/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

7.4.0

<https://github.com/FirebirdSQL/php-firebird>.

To enable Firebird/InterBase support configure PHP `--with-interbase[=DIR]`, where DIR is the Firebird/InterBase base install directory, which defaults to `/usr`.

> [!NOTE]
> `fbclient.dll,gds32.dll`
>
> If you installed the Firebird/InterBase database server on the same machine PHP is running on, you will have this DLL already and `fbclient.dll,gds32.dll` (gds32.dll is generated from the installer for legacy applications) will already be in the `PATH`.
