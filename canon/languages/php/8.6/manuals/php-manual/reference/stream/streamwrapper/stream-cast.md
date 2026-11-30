<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/stream-cast.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::stream_cast

Retrieve the underlying resource

# Description

    resource streamWrapper::stream_cast(int $cast_as)

This method is called in response to `stream_select`.

# Parameters

`cast_as`  
Can be `STREAM_CAST_FOR_SELECT` when `stream_select` is calling `stream_cast` or `STREAM_CAST_AS_STREAM` when `stream_cast` is called for other uses.

# Return Values

Should return the underlying stream resource used by the wrapper, or `false`.

# See Also

`stream_select`
