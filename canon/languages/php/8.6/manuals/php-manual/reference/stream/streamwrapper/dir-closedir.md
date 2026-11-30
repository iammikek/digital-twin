<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/dir-closedir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::dir_closedir

Close directory handle

# Description

    bool streamWrapper::dir_closedir()

This method is called in response to `closedir`.

Any resources which were locked, or allocated, during opening and use of the directory stream should be released.

# Parameters

# Return Values

# See Also

`closedir`, streamWrapper::dir_opendir
