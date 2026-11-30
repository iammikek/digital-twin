<!-- Source: PHP Documentation, php/doc-en, reference/session/sessionupdatetimestamphandlerinterface/validateid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SessionUpdateTimestampHandlerInterface::validateId

Validate ID

# Description

    bool SessionUpdateTimestampHandlerInterface::validateId(string $id)

Validates a given session ID. A session ID is valid, if a session with that ID already exists. This function is automatically executed when a session is to be started, a session ID is supplied and [session.use_strict_mode](#ini.session.use-strict-mode) is enabled.

# Parameters

`id`  
The session ID.

# Return Values

Returns `true` for valid ID, `false` otherwise. Note that this value is returned internally to PHP for processing.
