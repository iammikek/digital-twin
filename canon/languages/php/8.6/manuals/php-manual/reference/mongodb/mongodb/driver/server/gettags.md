<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/gettags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::getTags

Returns an array of tags describing this server in a replica set

# Description

    array MongoDB\Driver\Server::getTags()

Returns an `array` of [tags](https://www.mongodb.com/docs/manual/reference/glossary/#term-tag) used to describe this server in a replica set. The array will contain zero or more `string` key and value pairs.

# Parameters

# Return Values

Returns an `array` of tags used to describe this server in a replica set.

# Errors/Exceptions

# See Also

MongoDB\Driver\Server::getInfo
