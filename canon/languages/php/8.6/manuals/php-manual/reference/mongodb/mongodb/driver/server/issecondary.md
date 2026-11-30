<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/issecondary.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::isSecondary

Checks if this server is a secondary member of a replica set

# Description

    bool MongoDB\Driver\Server::isSecondary()

Returns whether this server is a [secondary member](https://www.mongodb.com/docs/manual/reference/glossary/#term-secondary) of a replica set.

# Parameters

# Return Values

Returns `true` if this server is a secondary member of a replica set, and `false` otherwise.

# Errors/Exceptions

# See Also

MongoDB\Driver\Server::getInfo
