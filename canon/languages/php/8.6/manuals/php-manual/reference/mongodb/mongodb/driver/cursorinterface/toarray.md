<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/cursorinterface/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\CursorInterface::toArray

Returns an array containing all results for this cursor

# Description

    array MongoDB\Driver\CursorInterface::toArray()

Iterates the cursor and returns its results in an array. `MongoDB\Driver\CursorInterface::setTypeMap` may be used to control how documents are unserialized into PHP values.

# Parameters

# Return Values

Returns an `array` containing all results for this cursor.

# Errors/Exceptions

# See Also

MongoDB\Driver\Cursor::toArray

MongoDB\Driver\CursorInterface::setTypeMap
