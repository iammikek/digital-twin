<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-server-secret.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_server_secret

Returns the shared secret

# Description

    string radius_server_secret(resource $radius_handle)

The shared secret is needed as salt for demangling mangled data like passwords and encryption-keys.

# Parameters

# Return Values

Returns the server's shared secret as string, or `false` on error.
