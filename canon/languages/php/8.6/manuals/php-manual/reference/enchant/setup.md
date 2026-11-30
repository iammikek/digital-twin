<!-- Source: PHP Documentation, php/doc-en, reference/enchant/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

This version uses the functions of the [Enchant library](https://rrthomas.github.io/enchant/) by Dom Lachowicz. You need Enchant 1.2.4 or later. Enchant 2.0.0 or later is only supported as of PHP 8.0.0.

Enchant also requires [Glib 2.6](https://ftp.gnome.org/pub/gnome/sources/glib/) or greater. Pre-compiled Windows libraries are available from <https://ftp.gnome.org/pub/gnome/binaries/win32/glib/>.

## Resource Types

Prior to PHP 8.0.0, there are two types of resources in this extension. The first one is the broker (backends manager) and the second is for the dictionary.
