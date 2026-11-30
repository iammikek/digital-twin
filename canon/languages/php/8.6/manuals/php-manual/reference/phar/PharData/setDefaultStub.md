<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/setDefaultStub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::setDefaultStub

Dummy function (Phar::setDefaultStub is not valid for PharData)

# Description

    bool PharData::setDefaultStub([string $index = null], [string $webIndex = null])

Non-executable tar/zip archives cannot have a stub, so this method simply throws an exception.

# Parameters

`index`  
Relative path within the phar archive to run if accessed on the command-line

`webIndex`  
Relative path within the phar archive to run if accessed through a web browser

# Return Values

# Errors/Exceptions

Throws `PharException` on all method calls

# Changelog

| Version | Description                 |
|---------|-----------------------------|
| 8.0.0   | `webIndex` is nullable now. |

# See Also

`Phar::setDefaultStub`
