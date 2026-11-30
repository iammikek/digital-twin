<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-publickey-remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_publickey_remove

Remove an authorized publickey

# Description

    bool ssh2_publickey_remove(resource $pkey, string $algoname, string $blob)

Removes an authorized publickey.

# Parameters

`pkey`  
Publickey Subsystem Resource

`algoname`  
Publickey algorithm (e.g.): ssh-dss, ssh-rsa

`blob`  
Publickey blob as raw binary data

# Return Values

# Notes

# See Also

ssh2_publickey_init

ssh2_publickey_add

ssh2_publickey_list
