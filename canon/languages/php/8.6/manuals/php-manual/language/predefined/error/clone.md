<!-- Source: PHP Documentation, php/doc-en, language/predefined/error/clone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Error::\_\_clone

Clone the error

# Description

    void Error::__clone()

Errors do not support cloning; this method exists only to prevent it.

> [!WARNING]
> Errors cannot be cloned, whether they are instances of Error or of a subclass. Attempting to [clone](#language.oop5.cloning) an error throws an Error, which may be caught.

# Parameters

# Return Values

# Errors/Exceptions

Attempting to clone an error throws an Error with the following message: `Trying to clone an uncloneable object of class ClassName`.

# Changelog

| Version | Description                          |
|---------|--------------------------------------|
| 8.1.0   | Error::\_\_clone is no longer final. |
