<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-register-shutdown.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_register_shutdown

Session shutdown function

# Description

    void session_register_shutdown()

Registers `session_write_close` as a shutdown function.

# Parameters

# Return Values

# Errors/Exceptions

Emits `E_WARNING` if registering the shutdown function fails.
