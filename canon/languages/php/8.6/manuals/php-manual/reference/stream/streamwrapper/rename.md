<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/rename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::rename

Renames a file or directory

# Description

    bool streamWrapper::rename(string $path_from, string $path_to)

This method is called in response to `rename`.

Should attempt to rename `path_from` to `path_to`

> [!NOTE]
> In order for the appropriate error message to be returned this method should *not* be defined if the wrapper does not support renaming files.

# Parameters

`path_from`  
The URL to the current file.

`path_to`  
The URL which the `path_from` should be renamed to.

# Return Values

# Errors/Exceptions

# Notes

# See Also

`rename`
