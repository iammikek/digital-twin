<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::\_\_toString

Returns the current line as a string

# Description

    string SplFileObject::__toString()

This method will return the current line as a string.

# Parameters

# Return Values

Returns the current line as a string.

# Changelog

| Version | Description |
|----|----|
| 8.1.14, 8.2.1 | Changed from an alias of SplFileObject::fgets to an implementation of SplFileObject::current which returns a CSV string when the `SplFileObject::READ_CSV` flag is set. |
| 7.2.19, 7.3.6 | Changed from an alias of SplFileObject::current to an alias of SplFileObject::fgets. |
