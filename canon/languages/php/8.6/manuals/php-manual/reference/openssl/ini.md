<!-- Source: PHP Documentation, php/doc-en, reference/openssl/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name           | Default  | Changeable   | Changelog |
|----------------|----------|--------------|-----------|
| openssl.cafile | ""       | `INI_PERDIR` |           |
| openssl.capath | ""       | `INI_PERDIR` |           |
| openssl.libctx | "custom" | `INI_PERDIR` |           |

openssl Configure Options

`openssl.cafile` `string`  
Location of Certificate Authority file on local filesystem which should be used with the verify_peer context option to authenticate the identity of the remote peer.

`openssl.capath` `string`  
If cafile is not specified or if the certificate is not found there, the directory pointed to by capath is searched for a suitable certificate. capath must be a correctly hashed certificate directory.

`openssl.libctx` `string`  
Specifies the type of OpenSSL library context to use. The default value, `custom`, creates a separate library context for each worker or thread. This improves isolation from other libraries using OpenSSL and, in ZTS builds, increases separation between threads. It is also possible to use the `default` value, which causes PHP to use OpenSSL's global default library context.

See also the [SSL stream context](#context.ssl) options.
