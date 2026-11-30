<!-- Source: PHP Documentation, php/doc-en, reference/com/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

COM functions are only available for the Windows version of PHP.

.Net support requires the .Net runtime.

## Installation

This extension requires `php_com_dotnet.dll` to be enabled inside of `php.ini` in order to use these functions.

As of PHP 8.5.0, this extension is built as a shared extension by default.

You are responsible for installing support for the various COM objects that you intend to use (such as MS Word); we don't and can't bundle all of those with PHP.
