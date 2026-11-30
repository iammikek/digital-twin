<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-request-authenticator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_request_authenticator

Returns the request authenticator

# Description

    string radius_request_authenticator(resource $radius_handle)

The request authenticator is needed for demangling mangled data like passwords and encryption-keys.

# Parameters

# Return Values

Returns the request authenticator as string, or `false` on error.

# See Also

radius_demangle
