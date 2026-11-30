<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_warning/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_warning::next

Fetch next warning

# Description

    bool mysqli_warning::next()

Change warning information to the next warning if possible.

Once the warning has been set to the next warning, new values of properties `message`, `sqlstate` and `errno` of `mysqli_warning` are available.

# Parameters

# Return Values

Returns `true` if next warning was fetched successfully. If there are no more warnings, it will return `false`
