<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-publickey-init.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_publickey_init

Initialize Publickey subsystem

# Description

    resource ssh2_publickey_init(resource $session)

Request the Publickey subsystem from an already connected SSH2 server.

The publickey subsystem allows an already connected and authenticated client to manage the list of authorized public keys stored on the target server in an implementation agnostic manner. If the remote server does not support the publickey subsystem, the `ssh2_publickey_init` function will return `false`.

# Parameters

`session`  

# Return Values

Returns an `SSH2 Publickey Subsystem` resource for use with all other ssh2_publickey\_\*() methods.

# Notes

# See Also

ssh2_publickey_add

ssh2_publickey_remove

ssh2_publickey_list
