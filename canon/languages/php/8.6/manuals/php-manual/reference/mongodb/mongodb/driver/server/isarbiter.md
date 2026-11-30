<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/isarbiter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::isArbiter

Checks if this server is an arbiter member of a replica set

# Description

    bool MongoDB\Driver\Server::isArbiter()

Returns whether this server is an [arbiter member](https://www.mongodb.com/docs/manual/reference/glossary/#term-arbiter) of a replica set.

# Parameters

# Return Values

Returns `true` if this server is an arbiter member of a replica set, and `false` otherwise.

# Errors/Exceptions

# See Also

MongoDB\Driver\Server::getInfo
