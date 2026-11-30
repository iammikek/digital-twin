<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/setsaslauthdata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::setSaslAuthData

Set the credentials to use for authentication

# Description

    bool Memcached::setSaslAuthData(string $username, string $password)

`Memcached::setSaslAuthData` sets the username and password that should be used for SASL authentication with the memcache servers.

*This method is only available when the memcached extension is built with SASL support.* Please refer to [Memcached setup](#memcached.setup) for how to do this.

# Parameters

`username`  
The username to use for authentication.

`password`  
The password to use for authentication.

# Return Values
