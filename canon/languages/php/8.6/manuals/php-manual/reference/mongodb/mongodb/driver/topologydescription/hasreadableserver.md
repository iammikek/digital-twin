<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/topologydescription/hasreadableserver.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\TopologyDescription::hasReadableServer

Returns whether the topology has a readable server

# Description

    bool MongoDB\Driver\TopologyDescription::hasReadableServer([MongoDB\Driver\ReadPreference $readPreference = null])

Returns whether the topology has a readable server or, if `readPreference` is specified, a server matching the specified read preference.

# Parameters

# Return Values

Returns whether the topology has a readable server or, if `readPreference` is specified, a server matching the specified read preference.

# Errors/Exceptions
