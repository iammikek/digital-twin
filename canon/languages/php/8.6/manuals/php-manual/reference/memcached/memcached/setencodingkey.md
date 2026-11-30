<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/setencodingkey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::setEncodingKey

Set AES encryption key for data in Memcached

# Description

    bool Memcached::setEncodingKey(string $key)

This method sets the AES encryption/decryption key for data written to and read from Memcached.

# Parameters

`key`  
The AES key.

# Return Values

# See Also

Memcached::get

Memcached::add

Memcached::set
