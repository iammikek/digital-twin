<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-key-export-revocation.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_key_export_revocation

Generate and export primary key revocation signature

# Description

    string rnp_key_export_revocation(RnpFFI $ffi, string $key_fp, int $flags, [array $options])

Note: to revoke a key you'll need to import this signature into the keystore or use `rnp_key_revoke` function.

# Parameters

`ffi`  

`key_fp`  
Key fingerprint of the primary key to be revoked.

`flags`  
`RNP_KEY_EXPORT_ARMORED` or 0.

`options`  
An associative array with options.

| Key | Data type | Description |
|----|----|----|
| `"hash"` | string | Set hash algorithm used during signature calculation. |
| `"code"` | string | Code reason for revocation code. Possible values: 'no', 'superseded', 'compromised', 'retired'. If not defined, then value 'no' will be used by default. |
| `"reason"` | string | Textual representation of the reason for revocation. |

# Return Values

Exported revocation signature on success.
