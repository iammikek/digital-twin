<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/stream-write.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::stream_write

Write to stream

# Description

    int streamWrapper::stream_write(string $data)

This method is called in response to `fwrite`.

> [!NOTE]
> Remember to update the current position of the stream by number of bytes that were successfully written.

# Parameters

`data`  
Should be stored into the underlying stream.

> [!NOTE]
> If there is not enough room in the underlying stream, store as much as possible.

# Return Values

Should return the number of bytes that were successfully stored, or 0 if none could be stored.

# Errors/Exceptions

> [!NOTE]
> If the return value is greater the length of `data`, `E_WARNING` will be emitted and the return value will truncated to its length.

# See Also

`fwrite`
