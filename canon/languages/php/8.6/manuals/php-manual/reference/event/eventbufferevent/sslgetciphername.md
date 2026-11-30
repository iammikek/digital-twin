<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/sslgetciphername.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::sslGetCipherName

Returns the current cipher name of the SSL connection

# Description

    string EventBufferEvent::sslGetCipherName()

Retrieves name of cipher used by current SSL connection.

> [!NOTE]
> This function is available only if `Event` is compiled with OpenSSL support.

# Parameters

# Return Values

Returns the current cipher name of the SSL connection, or `false` on error.
