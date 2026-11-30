<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/sslgetcipherversion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::sslGetCipherVersion

Returns version of cipher used by current SSL connection

# Description

    string EventBufferEvent::sslGetCipherVersion()

Retrieves version of cipher used by current SSL connection.

> [!NOTE]
> This function is available only if `Event` is compiled with OpenSSL support.

# Parameters

# Return Values

Returns the current cipher version of the SSL connection, or `false` on error.
