<!-- Source: PHP Documentation, php/doc-en, reference/readline/functions/readline-callback-read-char.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

readline_callback_read_char

Reads a character and informs the readline callback interface when a line is received

# Description

    void readline_callback_read_char()

Reads a character of user input. When a line is received, this function informs the readline callback interface installed using `readline_callback_handler_install` that a line is ready for input.

# Parameters

# Return Values

# Examples

See `readline_callback_handler_install` for an example of how to use the readline callback interface.

# See Also

readline_callback_handler_install

readline_callback_handler_remove
