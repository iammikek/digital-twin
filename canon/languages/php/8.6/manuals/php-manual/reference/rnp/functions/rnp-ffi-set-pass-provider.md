<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-ffi-set-pass-provider.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_ffi_set_pass_provider

Set password provider callback function

# Description

    bool rnp_ffi_set_pass_provider(RnpFFI $ffi, callable $password_callback)

Sets password provider function. This function can ask for the password on a standard input (if PHP script is executed in a command line environment), display GUI dialog or provide password in any other possible ways. Requested passwords are used to encrypt or decrypt secret keys or perform symmetric encryption/decryption operations.

# Parameters

`ffi`  

`password_callback`  
The function that is to be called for every password request. It has the following signature:

    bool password_callback(string $key_fp, string $pgp_context, string $password)

`$key_fp` - The key fingerprint, if any. Can be empty., `$pgp_context` - String describing why the key is being requested., `$password` - Password string reference where provided password should be stored to. Callback function should return `true` if password was successfully set.

# Return Values

Returns `true` on success.

# Examples

<div class="example">

<div class="title">

simple callback function example

</div>

```
<?php
function password_callback(string $key_fp, string $pgp_context, string &$password)
{
    $password = "password";

    return true;
}

$ffi = rnp_ffi_create('GPG', 'GPG');

rnp_ffi_set_pass_provider($ffi, 'password_callback');

      
```

</div>
