<!-- Source: PHP Documentation, php/doc-en, reference/session/sessionhandler/close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SessionHandler::close

Close the session

# Description

    bool SessionHandler::close()

Closes the current session. This method is automatically executed internally by PHP when closing the session, or explicitly via `session_write_close` (which first calls the `SessionHandler::write`).

This method wraps the internal PHP save handler defined in the [session.save_handler](#ini.session.save-handler) ini setting that was set before this handler was activated by `session_set_save_handler`.

If this class is extended by inheritance, calling the parent `close` method will invoke the wrapper for this method and therefore invoke the associated internal callback. This allows the method to be overridden and or intercepted.

For more information on what this method is expected to do, please refer to the documentation at `SessionHandlerInterface::close`.

# Parameters

# Return Values
