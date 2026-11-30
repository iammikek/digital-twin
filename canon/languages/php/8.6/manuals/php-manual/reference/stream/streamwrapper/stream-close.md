<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/stream-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::stream_close

Close a resource

# Description

    void streamWrapper::stream_close()

This method is called in response to `fclose`.

All resources that were locked, or allocated, by the wrapper should be released.

# Parameters

# Return Values

# See Also

`fclose`, streamWrapper::dir_closedir
