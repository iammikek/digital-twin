<!-- Source: PHP Documentation, php/doc-en, reference/readline/functions/readline-callback-handler-remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

readline_callback_handler_remove

Removes a previously installed callback handler and restores terminal settings

# Description

    bool readline_callback_handler_remove()

Removes a previously installed callback handler and restores terminal settings.

# Parameters

# Return Values

Returns `true` if a previously installed callback handler was removed, or `false` if one could not be found.

# Examples

See `readline_callback_handler_install` for an example of how to use the readline callback interface.

# See Also

readline_callback_handler_install

readline_callback_read_char
