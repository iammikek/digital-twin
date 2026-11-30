<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/check.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::check

Creates EvCheck object associated with the current event loop instance

# Description

    EvCheck EvLoop::check(string $callback, [string $data], [string $priority])

Creates EvCheck object associated with the current event loop instance.

# Parameters

All parameters have the same meaning as for EvCheck::\_\_construct

# Return Values

Returns EvCheck object on success.

# See Also

EvCheck::\_\_construct
