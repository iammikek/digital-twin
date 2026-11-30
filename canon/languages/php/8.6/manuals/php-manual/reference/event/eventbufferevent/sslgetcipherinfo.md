<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/sslgetcipherinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::sslGetCipherInfo

Returns a textual description of the cipher

# Description

    string EventBufferEvent::sslGetCipherInfo()

Retrieves description of the current cipher by means of the `SSL_CIPHER_description` SSL API function (see *SSL_CIPHER_get_name(3)* man page).

> [!NOTE]
> This function is available only if `Event` is compiled with OpenSSL support.

# Parameters

# Return Values

Returns a textual description of the cipher on success, or `false` on error.
