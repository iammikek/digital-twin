<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/getmypid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

getmypid

Gets PHP's process ID

# Description

    int getmypid()

Gets the current PHP process ID.

# Parameters

# Return Values

Returns the current PHP process ID, or `false` on error.

# Notes

> [!WARNING]
> Process IDs are not unique, thus they are a weak entropy source. We recommend against relying on pids in security-dependent contexts.

# See Also

`getmygid`, `getmyuid`, `get_current_user`, `getmyinode`, `getlastmod`
