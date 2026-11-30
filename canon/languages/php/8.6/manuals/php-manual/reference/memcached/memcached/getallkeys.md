<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/getallkeys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::getAllKeys

Gets the keys stored on all the servers

# Description

    array Memcached::getAllKeys()

`Memcached::getAllKeys` queries each memcache server and retrieves an array of all keys stored on them at that point in time. This is not an atomic operation, so it isn't a truly consistent snapshot of the keys at point in time. As memcache doesn't guarantee to return all keys you also cannot assume that all keys have been returned.

> [!NOTE]
> This method is intended for debugging purposes and should not be used at scale!

# Parameters

# Return Values

Returns the keys stored on all the servers on success.
