<!-- Source: PHP Documentation, php/doc-en, reference/enchant/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

Provided the [required libraries](#enchant.requirements) are installed, users may enable enchant by adding the `--with-enchant[=dir]` option when compiling PHP.

Windows users must enable `php_enchant.dll` in order to use this extension.

> [!NOTE]
> `libenchant.dll`, `glib-2.dll`, `gmodule-2.dll`.
>
> Furthermore, it is necessary to copy at least one of the shipped providers in `lib\enchant` to `\usr\local\lib\enchant-2` (which is an absolute path from the root of the *current drive*). Prior to PHP 8.0.0, i.e. using Enchant v1, the providers had to be copied to `C:\enchant_plugins` instead, where this path could be customized by creating the registry value `HKEY_CURRENT_USER\SOFTWARE\Enchant\Config\Module_Dir` and setting it to the desired path.
