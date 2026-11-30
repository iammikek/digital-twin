<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-key-export-autocrypt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_key_export_autocrypt

Export minimal key for autocrypt feature (just 5 packets: key, uid, signature, encryption subkey, signature)

# Description

    string rnp_key_export_autocrypt(RnpFFI $ffi, string $key_fp, string $subkey_fp, string $uid, int $flags)

# Parameters

`ffi`  

`key_fp`  
Primary key fingerprint.

`subkey_fp`  
Subkey to export. Can be an empty string to pick the first suitable subkey.

`uid`  
User ID to export. Can be an empty string if exported key has only one uid.

`flags`  
Only `RNP_KEY_EXPORT_BASE64` is currently supported. Enabling it would export base64-encoded key data instead of binary.

# Return Values

OpenPGP packets of exported key on success.
