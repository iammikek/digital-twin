<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/setStub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::setStub

Dummy function (Phar::setStub is not valid for PharData)

# Description

    true PharData::setStub(resource $stub, [int $length = -1])

Non-executable tar/zip archives cannot have a stub, so this method simply throws an exception.

# Parameters

`stub`  
Formally, a string or an open stream handle to use as the executable stub for this phar archive. This parameter is ignored.

`length`  
`stub` in bytes. This parameter is ignored.

# Return Values

# Errors/Exceptions

Throws `PharException` on all method calls

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`Phar::setStub`
