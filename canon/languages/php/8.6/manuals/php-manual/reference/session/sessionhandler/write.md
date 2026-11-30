<!-- Source: PHP Documentation, php/doc-en, reference/session/sessionhandler/write.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SessionHandler::write

Write session data

# Description

    bool SessionHandler::write(string $id, string $data)

Writes the session data to the session storage. Called by normal PHP shutdown, by `session_write_close`, or when `session_register_shutdown` fails. PHP will call `SessionHandler::close` immediately after this method returns.

This method wraps the internal PHP save handler defined in the [session.save_handler](#ini.session.save-handler) ini setting that was set before this handler was set by `session_set_save_handler`.

If this class is extended by inheritance, calling the parent `write` method will invoke the wrapper for this method and therefore invoke the associated internal callback. This allows this method to be overridden and or intercepted and filtered (for example, encrypting the `data` value before sending it to the parent `write` method).

For more information on what this method is expected to do, please refer to the documentation at `SessionHandlerInterface::write`.

# Parameters

`id`  
The session id.

`data`  
The encoded session data. This data is the result of the PHP internally encoding the `$_SESSION` superglobal to a serialized string and passing it as this parameter. Please note sessions use an alternative serialization method.

# Return Values

# See Also

The [session.serialize_handler](#ini.session.serialize-handler) configuration directive.
