<!-- Source: PHP Documentation, php/doc-en, language/predefined/exception/clone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Exception::\_\_clone

Clone the exception

# Description

    void Exception::__clone()

Exceptions do not support cloning; this method exists only to prevent it.

> [!WARNING]
> Exceptions cannot be cloned, whether they are instances of Exception or of a subclass. Attempting to [clone](#language.oop5.cloning) an exception throws an Error, which may be caught.

# Parameters

# Return Values

# Errors/Exceptions

Attempting to clone an exception throws an Error with the following message: `Trying to clone an uncloneable object of class ClassName`.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | Exception::\_\_clone is no longer declared final, because [declaring a private method final](#language.oop5.final) emits a warning as of PHP 8.0.0. Exceptions remain uncloneable. |
