<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/stream-flush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::stream_flush

Flushes the output

# Description

    bool streamWrapper::stream_flush()

This method is called in response to `fflush` and when the stream is being closed while any unflushed data has been written to it before.

If you have cached data in your stream but not yet stored it into the underlying storage, you should do so now.

# Parameters

# Return Values

Should return `true` if the cached data was successfully stored (or if there was no data to store), or `false` if the data could not be stored.

# Notes

> [!NOTE]
> If not implemented, `false` is assumed as the return value.

# See Also

`fflush`
