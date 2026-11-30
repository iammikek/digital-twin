<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/cursorinterface/getid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\CursorInterface::getId

Returns the ID for this cursor

# Description

    MongoDB\BSON\Int64 MongoDB\Driver\CursorInterface::getId()

Returns the ID for this cursor, which uniquely identifies the cursor on the server.

# Parameters

# Return Values

Returns the ID for this cursor.

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.20.0 | Added `MongoDB\BSON\Int64` to the tentative return type for this method. `MongoDB\Driver\CursorId` will be removed from the return type in version 2.0. |

# See Also

MongoDB\Driver\Cursor::getId

MongoDB\Driver\CursorId

MongoDB\BSON\Int64
