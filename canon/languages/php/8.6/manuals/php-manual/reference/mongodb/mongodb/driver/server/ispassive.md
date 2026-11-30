<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/ispassive.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::isPassive

Checks if this server is a passive member of a replica set

# Description

    bool MongoDB\Driver\Server::isPassive()

Returns whether this server is a [passive member](https://www.mongodb.com/docs/manual/reference/glossary/#term-passive-member) of a replica set (i.e. its priority is `0`).

# Parameters

# Return Values

Returns `true` if this server is a passive member of a replica set, and `false` otherwise.

# Errors/Exceptions

# See Also

MongoDB\Driver\Server::getInfo
