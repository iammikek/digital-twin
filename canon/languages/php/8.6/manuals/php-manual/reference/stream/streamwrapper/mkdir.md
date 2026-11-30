<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/mkdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::mkdir

Create a directory

# Description

    bool streamWrapper::mkdir(string $path, int $mode, int $options)

This method is called in response to `mkdir`.

> [!NOTE]
> In order for the appropriate error message to be returned this method should *not* be defined if the wrapper does not support creating directories.

# Parameters

`path`  
Directory which should be created.

`mode`  
The value passed to `mkdir`.

`options`  
A bitwise mask of values, such as `STREAM_MKDIR_RECURSIVE`.

# Return Values

# Errors/Exceptions

# Notes

# See Also

`mkdir`, streamwrapper::rmdir
