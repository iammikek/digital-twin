<!-- Source: PHP Documentation, php/doc-en, reference/session/sessionhandler/validateid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SessionHandler::validateId

Validate a session ID

# Description

    bool SessionHandler::validateId(string $id)

Validates a given session ID by delegating to the internal save handler. A session ID is valid if a session with that ID already exists. This method is called when a session is started with a supplied session ID and [session.use_strict_mode](#ini.session.use-strict-mode) is enabled.

# Parameters

`id`  
The session ID.

# Return Values

Returns `true` for a valid ID, `false` otherwise.

# Errors/Exceptions

Throws an Error if the session is not active, or if there is no default session handler to call.

If the parent save handler is not open, for example because a subclass overrides SessionHandler::open without calling the parent method, an `E_WARNING` is raised and `true` is returned.

# See Also

SessionUpdateTimestampHandlerInterface::validateId

SessionHandler::create_sid

session.use_strict_mode
