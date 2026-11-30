<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/cursor/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Cursor::rewind

Rewind the cursor to the first result

# Description

    void MongoDB\Driver\Cursor::rewind()

If the cursor has advanced beyond its first position, it can no longer be rewound.

# Parameters

# Return Values

`null`.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\LogicException

if this method is called after the cursor has advanced beyond its first position.

# See Also

Iterator::rewind
