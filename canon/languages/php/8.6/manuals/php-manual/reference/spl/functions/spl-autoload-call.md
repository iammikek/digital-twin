<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/spl-autoload-call.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

spl_autoload_call

Try all registered \_\_autoload() functions to load the requested class

# Description

    void spl_autoload_call(string $class)

This function can be used to manually search for a class, interface, trait, or enumeration using the registered \_\_autoload functions.

# Parameters

`class`  
The class name being searched.

# Return Values
