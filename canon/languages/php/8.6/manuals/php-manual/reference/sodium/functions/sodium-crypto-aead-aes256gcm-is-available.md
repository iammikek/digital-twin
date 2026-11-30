<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-crypto-aead-aes256gcm-is-available.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_crypto_aead_aes256gcm_is_available

Check if hardware supports AES256-GCM

# Description

    bool sodium_crypto_aead_aes256gcm_is_available()

The return value of this function depends on whether or not the hardware supports hardware-accelerated AES.

# Parameters

# Return Values

Returns `true` if it is safe to encrypt with AES-256-GCM, and `false` otherwise.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | This function may now return `true` on aarch64 CPUs with the ARM cryptographic extensions. Previously, hardware-accelerated AES-256-GCM was only detected on x86 and x86_64, and this function always returned `false` on aarch64. |
