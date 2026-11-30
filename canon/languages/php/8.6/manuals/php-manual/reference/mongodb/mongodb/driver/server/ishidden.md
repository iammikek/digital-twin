<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/ishidden.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::isHidden

Checks if this server is a hidden member of a replica set

# Description

    bool MongoDB\Driver\Server::isHidden()

Returns whether this server is a [hidden member](https://www.mongodb.com/docs/manual/reference/glossary/#term-hidden-member) of a replica set.

# Parameters

# Return Values

Returns `true` if this server is a hidden member of a replica set, and `false` otherwise.

# Errors/Exceptions

# See Also

MongoDB\Driver\Server::getInfo
