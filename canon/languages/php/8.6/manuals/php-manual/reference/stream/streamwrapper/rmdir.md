<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/rmdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::rmdir

Removes a directory

# Description

    bool streamWrapper::rmdir(string $path, int $options)

This method is called in response to `rmdir`.

> [!NOTE]
> In order for the appropriate error message to be returned this method should *not* be defined if the wrapper does not support removing directories.

# Parameters

`path`  
The directory URL which should be removed.

`options`  
A bitwise mask of values, such as `STREAM_MKDIR_RECURSIVE`.

# Return Values

# Errors/Exceptions

# Notes

# See Also

`rmdir`, streamwrapper::mkdir, streamwrapper::unlink
