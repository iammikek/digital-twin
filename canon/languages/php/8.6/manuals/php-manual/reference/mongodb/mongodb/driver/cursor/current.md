<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/cursor/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Cursor::current

Returns the current element

# Description

    array MongoDB\Driver\Cursor::current()

# Parameters

# Return Values

Returns the current result document as an array or object, depending on the cursor's type map. If iteration has not started or the current position is not valid, `null` will be returned.

# See Also

Iterator::current
