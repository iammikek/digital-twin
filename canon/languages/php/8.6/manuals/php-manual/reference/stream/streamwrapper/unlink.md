<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/unlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::unlink

Delete a file

# Description

    bool streamWrapper::unlink(string $path)

This method is called in response to `unlink`.

> [!NOTE]
> In order for the appropriate error message to be returned this method should *not* be defined if the wrapper does not support removing files.

# Parameters

`path`  
The file URL which should be deleted.

# Return Values

# Errors/Exceptions

# Notes

# See Also

`unlink`, streamWrapper::rmdir
