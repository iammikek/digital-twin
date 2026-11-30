<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-init.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_init

(Re-)initialize Eio

# Description

    void eio_init()

`eio_init` (re-)initializes Eio. It allocates memory for internal structures of libeio and Eio itself. You may call `eio_init` before using Eio functions. Otherwise it will be called internally first time you invoke an Eio function in a process.

> [!NOTE]
> This function was removed in version 3.0.0RC1 of the eio extension for PHP version 8 and higher.

# Parameters

# Return Values
