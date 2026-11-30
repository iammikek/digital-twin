<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/cursorinterface/isdead.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\CursorInterface::isDead

Checks if the cursor may have additional results

# Description

    bool MongoDB\Driver\CursorInterface::isDead()

Checks whether the cursor may have additional results available to read. A cursor is initially "alive" but may become "dead" for any of the following reasons: Advancing a non-tailable cursor did not return a document, The cursor encountered an error, The cursor read its last batch to completion, The cursor reached its configured limit This is primarily useful with tailable cursors.

# Parameters

# Return Values

Returns `true` if additional results are not available, and `false` otherwise.

# Errors/Exceptions

# See Also

MongoDB\Driver\Cursor::isDead
