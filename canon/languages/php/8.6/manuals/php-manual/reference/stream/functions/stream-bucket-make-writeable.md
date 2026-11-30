<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-bucket-make-writeable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_bucket_make_writeable

Returns a bucket object from the brigade to operate on

# Description

    StreamBucket stream_bucket_make_writeable(resource $brigade)

This function is called whenever there is the need to access and operate on the content contains in a brigade. It is typically called from php_user_filter::filter.

# Parameters

`brigade`  
The brigade to return a bucket object from.

# Return Values

Returns a bucket object or `null`.

# Changelog

| Version | Description |
|---------|-------------|
| 8.4.0   |             |

# See Also

`stream_bucket_append`, `stream_bucket_prepend`
