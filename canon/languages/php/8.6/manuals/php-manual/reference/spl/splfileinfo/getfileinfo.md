<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getfileinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getFileInfo

Gets an SplFileInfo object for the file

# Description

    SplFileInfo SplFileInfo::getFileInfo([string $class = null])

This method gets an `SplFileInfo` object for the referenced file.

# Parameters

`class`  
Name of an `SplFileInfo` derived class to use.

# Return Values

An `SplFileInfo` object created for the file.

# Changelog

| Version | Description              |
|---------|--------------------------|
| 8.0.0   | `class` is now nullable. |

# See Also

SplFileInfo::setInfoClass
