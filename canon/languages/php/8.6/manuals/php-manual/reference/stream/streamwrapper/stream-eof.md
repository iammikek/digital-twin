<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/stream-eof.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::stream_eof

Tests for end-of-file on a file pointer

# Description

    bool streamWrapper::stream_eof()

This method is called in response to `feof`.

# Parameters

# Return Values

Should return `true` if the read/write position is at the end of the stream and if no more data is available to be read, or `false` otherwise.

# Notes

> [!WARNING]
> When reading the whole file (for example, with `file_get_contents`), PHP will call streamWrapper::stream_read followed by streamWrapper::stream_eof in a loop but as long as streamWrapper::stream_read returns a non-empty string, the return value of streamWrapper::stream_eof is ignored.

# See Also

`feof`
