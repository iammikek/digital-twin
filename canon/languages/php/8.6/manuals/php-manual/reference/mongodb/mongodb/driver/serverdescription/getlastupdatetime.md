<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/serverdescription/getlastupdatetime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ServerDescription::getLastUpdateTime

Returns the server's last update time in microseconds

# Description

    int MongoDB\Driver\ServerDescription::getLastUpdateTime()

Returns the server's last update time in microseconds.

> [!NOTE]
> The returned value is a monotonic timestamp, which starts at an arbitrary point. As such, it is only suitable to compare with other return values from `MongoDB\Driver\ServerDescription::getLastUpdateTime`.

# Parameters

# Return Values

Returns the server's last update time in microseconds.

# Errors/Exceptions
